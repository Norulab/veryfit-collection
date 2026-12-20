"""Compiler les éditions VeryFit de Norulab avec CloudDialMake et contrôler les PNG du binaire."""
import argparse
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

from PIL import Image, ImageChops, ImageDraw, ImageOps
from PIL.PngImagePlugin import PngInfo

ROOT = Path(__file__).resolve().parent
slug=sys.argv.pop(1)
ASSETS=ROOT/'assets'/slug
LAYOUT=json.loads((ASSETS/'layout.json').read_text())
PROFILES = {
    "IDW13": ((240, 284), (174, 196)),
    "IDW20": ((320, 385), (272, 324)),
}


def write_json(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n")


def transparent_digits():
    digits={}
    frame=Image.open(ASSETS/'main.png').convert('RGBA')
    for group,key,sign in [('time','time','colon'),('calendar','date','dash')]:
        row=LAYOUT['rows'][key]
        for i in range(10):digits[group,str(i)]=Image.open(ASSETS/f'{key}-{i}.png').convert('RGBA')
        x=row['x']+2*row['w']
        digits[group,sign]=frame.crop((x,row['y'],x+row['gap'],row['y']+row['h']))
    return digits


def prepare(studio, model, stage, digits):
    from watchdialedit.core.preview_state import PreviewState
    from watchdialedit.core.project import Project
    from watchdialedit.core.renderer import render_face

    size, preview_size = PROFILES[model]
    background=Image.open(ASSETS/'main.png').convert("RGB").resize(size,Image.Resampling.LANCZOS)
    background.save(stage / "background.png")
    layout = json.loads((studio / "iwf_template" / model.lower() / "iwf.json").read_text())
    assert layout["deviceId"] == model
    layout.update(name=LAYOUT["name"], author="Norulab", bkground="background.png", item=[])
    width, height = size
    fonts = []
    for group, widget, digit_w, glyph_h, sign_w, y, sign in [
        ("time", "time", 67/466,100/466,32/466,LAYOUT["rows"]["time"]["y"]/466, "colon"),
        ("calendar", "date", 18/466,26/466,12/466,LAYOUT["rows"]["date"]["y"]/466, "dash"),
    ]:
        (stage / group).mkdir()
        cell = round(width * digit_w)
        narrow = round(width * sign_w)
        h = round(height * glyph_h)
        w = 4 * cell + narrow
        x = (width - w) // 2
        top = round(height * y)
        cream=digits[group,"0"].getpixel((0,0))[:3]
        ImageDraw.Draw(background).rectangle((x-1,top-1,x+w,top+h),fill=cream)
        background.save(stage / 'background.png')
        for i in range(11):
            name, gw = (sign, narrow) if i == 10 else (str(i), cell)
            letter = digits[group, name].resize((gw,h), Image.Resampling.LANCZOS)
            tile = Image.new("RGB", (gw,h), cream)
            tile.paste(letter, (0,0), letter)
            tile.save(stage / group / f"{i}.png")
        layer = dict(widget="custom", type=widget, x=x, y=top, w=w, h=h,
                     fgcolor="0xFFFFFFFF", fgrender="0x0", align="center", font=group, fontnum=11)
        if widget == "date":
            layer["style"] = 1  # DD-MM
        layout["item"].append(layer)
        fonts.append(dict(name=group, bpp=16, format="png"))
    write_json(stage / "iwf.json", layout)
    write_json(stage / "font.json", {"item": fonts})
    reference = render_face(Project.open(str(stage)), PreviewState(year=2026,month=12,day=3))
    assert not reference.unsupported and reference.image.size == size
    ImageOps.pad(reference.image.convert("RGB"), preview_size, method=Image.Resampling.LANCZOS,
                 color="black").save(stage / "preview.png")


def verify(binary, model, stage, decoded, qa):
    from veryemulate.iwf_format import load_watchface
    from watchdialedit.core.preview_state import PreviewState
    from watchdialedit.core.project import Project
    from watchdialedit.core.renderer import render_face

    container = load_watchface(str(binary))
    assert not container.warnings and container.version == 1
    expected_names = {"iwf.json", "font.json"}
    for name in sorted(stage.glob("*.json")):
        payload = container.get(name.name).data
        assert json.loads(payload) == json.loads(name.read_bytes())
        (decoded/name.name).write_bytes(payload)
    for file in sorted(stage.rglob("*.png")):
        rel = file.relative_to(stage)
        name = file.name if len(rel.parts) == 1 else f"{rel.parent.name}_{file.stem}"
        expected_names.add(name)
        raw = container.get_image(name)
        assert raw is not None and not raw.warnings, (name,getattr(raw,'warnings','missing'))
        image = Image.frombytes("RGBA", (raw.width,raw.height), raw.to_rgba_bytes())
        assert image.getchannel("A").getextrema() == (255,255), name
        dest = decoded/rel
        dest.parent.mkdir(parents=True, exist_ok=True)
        image.save(dest)
        with Image.open(file) as original:
            assert original.size == image.size
            diff = ImageChops.difference(original.convert("RGB"), image.convert("RGB"))
            maximum = tuple(hi for _,hi in diff.getextrema())
            assert all(a <= b for a,b in zip(maximum, (7,3,7))), (name, maximum)
    assert len(container.entries) == len(expected_names)
    assert expected_names == {e.name for e in container.entries}
    project = Project.open(str(decoded))
    width, height = PROFILES[model][0]
    qa.mkdir(exist_ok=True, parents=True)
    previous = None
    for name, hr, minute, month, day in [
        ("actif",10,8,12,3),("minute-suivante",10,9,12,3),
        ("fin-annee",23,59,12,31),("nouvel-an",0,0,1,1),("bissextile",12,0,2,29),
    ]:
        state = PreviewState(hour=hr,minute=minute,year=2028,month=month,day=day)
        result = render_face(project,state)
        assert not result.unsupported and result.image.size == (width,height)
        # Assemble an independent expectation from the decoded background and requested glyphs.
        with Image.open(decoded/"background.png") as original:
            expected = original.convert("RGBA")
        for layer, digits in zip(container.get_layout()["item"], (f"{hr:02}:{minute:02}", f"{day:02}-{month:02}")):
            x = layer["x"]
            for char in digits:
                index = char if char.isdigit() else "10"
                with Image.open(decoded/layer["font"]/(index+".png")) as glyph:
                    expected.alpha_composite(glyph,(x,layer["y"]))
                    x += glyph.width
            assert x == layer["x"] + layer["w"]
        assert expected.tobytes() == result.image.tobytes()
        assert previous != result.image.tobytes()
        previous = result.image.tobytes()
        result.image.convert("RGB").save(qa / (name + ".png"))


def write_zip(files, path):
    files["LICENSE.txt"]=(ROOT/"LICENSE").read_bytes()
    with ZipFile(path,"w") as archive:
        for name, payload in sorted(files.items()):
            info = ZipInfo(name, (2026,12,4,0,0,0))
            info.external_attr = 0o100644 << 16
            archive.writestr(info, payload, compress_type=ZIP_DEFLATED)
    with ZipFile(path) as archive:
        assert archive.testzip() is None
        assert all(archive.read(k) == v for k,v in files.items())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for arg in ("studio","emulateur","compilateur"):
        parser.add_argument(arg, type=Path)
    parser.add_argument("--sortie", type=Path, default=ROOT)
    args = parser.parse_args()
    sys.path[:0] = [str(args.studio.resolve()),str(args.emulateur.resolve())]
    digits = transparent_digits()
    for model in PROFILES:
        out = args.sortie/model.lower()
        out.mkdir(parents=True,exist_ok=True)
        with TemporaryDirectory() as working:
            base = Path(working)
            stage, decoded = base/"projet", base/"decode"
            stage.mkdir()
            decoded.mkdir()
            prepare(args.studio.resolve(), model, stage, digits)
            filename = f"{slug}-{model}"
            binary = base/(filename+".iwf")
            subprocess.run([args.compilateur.resolve(),stage,binary], check=True)
            verify(binary,model,stage,decoded,out/"qa")
            (out/binary.name).write_bytes(binary.read_bytes())
            assets = {f.relative_to(stage).as_posix(): f.read_bytes() for f in stage.rglob("*") if f.is_file()}
            write_zip(assets, out / (filename + "-project.zip"))
            assert len(binary.name.encode())<30
            print(model, binary.stat().st_size, "octets, cinq rendus contrôlés")


if __name__ == "__main__":
    main()
