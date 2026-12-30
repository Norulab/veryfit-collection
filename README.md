<a href="https://norulab.com/en/watch-faces/#atelier-15"><img src="https://norulab.com/assets/portfolio/norulab-studio.png" width="56" height="56" alt="Norulab"></a>

# Norulab • VeryFit watchfaces

[简体中文安装指南](README.zh-CN.md) · [Français](README.fr.md) · [Español](README.es.md) · [Català](README.ca.md)

Five designs, each built separately for **IDW13 (240 × 284)** and **TOOBUR IDW20 (320 × 385)**. Includes 24-hour time and a day-month date. The artwork is static.

![Top row IDW13, bottom row IDW20](preview.png)

[Choose your VeryFit model](https://norulab.com/en/watch-faces/#atelier-veryfit) · [Français](https://norulab.com/fr/cadrans/#atelier-veryfit) · [Español](https://norulab.com/es/esferas/#atelier-veryfit) · [Català](https://norulab.com/ca/esferes/#atelier-veryfit)

## Download

The [release](https://github.com/Norulab/veryfit-collection/releases/tag/v1.0.0) provides an IWF and editable project ZIP for each combination. Check the exact model before transferring. These are hardware previews, tested in software only. They are watchfaces, not firmware.

| Design | IDW13 | IDW20 |
| --- | --- | --- |
| Quai 08 | [IWF](https://github.com/Norulab/veryfit-collection/releases/download/v1.0.0/quai-08-IDW13.iwf) · [Project](https://github.com/Norulab/veryfit-collection/releases/download/v1.0.0/quai-08-IDW13-project.zip) | [IWF](https://github.com/Norulab/veryfit-collection/releases/download/v1.0.0/quai-08-IDW20.iwf) · [Project](https://github.com/Norulab/veryfit-collection/releases/download/v1.0.0/quai-08-IDW20-project.zip) |
| Balise | [IWF](https://github.com/Norulab/veryfit-collection/releases/download/v1.0.0/balise-IDW13.iwf) · [Project](https://github.com/Norulab/veryfit-collection/releases/download/v1.0.0/balise-IDW13-project.zip) | [IWF](https://github.com/Norulab/veryfit-collection/releases/download/v1.0.0/balise-IDW20.iwf) · [Project](https://github.com/Norulab/veryfit-collection/releases/download/v1.0.0/balise-IDW20-project.zip) |
| Magnetique | [IWF](https://github.com/Norulab/veryfit-collection/releases/download/v1.0.0/magnetique-IDW13.iwf) · [Project](https://github.com/Norulab/veryfit-collection/releases/download/v1.0.0/magnetique-IDW13-project.zip) | [IWF](https://github.com/Norulab/veryfit-collection/releases/download/v1.0.0/magnetique-IDW20.iwf) · [Project](https://github.com/Norulab/veryfit-collection/releases/download/v1.0.0/magnetique-IDW20-project.zip) |
| Motel 59 | [IWF](https://github.com/Norulab/veryfit-collection/releases/download/v1.0.0/motel-59-IDW13.iwf) · [Project](https://github.com/Norulab/veryfit-collection/releases/download/v1.0.0/motel-59-IDW13-project.zip) | [IWF](https://github.com/Norulab/veryfit-collection/releases/download/v1.0.0/motel-59-IDW20.iwf) · [Project](https://github.com/Norulab/veryfit-collection/releases/download/v1.0.0/motel-59-IDW20-project.zip) |
| Ligne de fuite | [IWF](https://github.com/Norulab/veryfit-collection/releases/download/v1.0.0/ligne-de-fuite-IDW13.iwf) · [Project](https://github.com/Norulab/veryfit-collection/releases/download/v1.0.0/ligne-de-fuite-IDW13-project.zip) | [IWF](https://github.com/Norulab/veryfit-collection/releases/download/v1.0.0/ligne-de-fuite-IDW20.iwf) · [Project](https://github.com/Norulab/veryfit-collection/releases/download/v1.0.0/ligne-de-fuite-IDW20-project.zip) |

Open an extracted project in Cloud Dial Studio to inspect it. For IDW20, use VeryLoad on a Bluetooth-enabled computer. Scan for your watch, connect, browse to the matching IDW20 IWF and upload. Keep the original file name. An equivalent physical transfer path for IDW13 is unverified.

More designs · Rivage Crique Azur for [IDW13](https://norulab.com/en/watch-faces/#rivage-veryfit-idw13) and [TOOBUR IDW20](https://norulab.com/en/watch-faces/#rivage-veryfit-idw20).

## Reproduce

Use Python 3, Pillow, a recent Clang C/C++ toolchain and the following pinned checkouts under a common directory.

- [VeryLoad and CloudDialMake](https://github.com/coolsteel712/VeryLoad/tree/95b05cade9ac00970bbc72ec897ba4c4a14020e8) in VeryLoad
- [Cloud Dial Studio](https://github.com/VortexWatch/Cloud-Dial-Studio/tree/c6563954b0bd43bdfb6d07c5c7722a2ef8a02346) in Cloud-Dial-Studio
- [VeryEmulate](https://github.com/VortexWatch/VeryEmulate/tree/5c6c8f58fba04ba1506efc7b3ce45660fae29c1a) in VeryEmulate

Run `TOOLS=/path/to/common/directory sh build.sh`. The build wrapper initializes CloudDialMake's reserved RAW header bytes in a temporary build copy. The verifier decodes all 24 images in each IWF, compares both JSON layouts and checks five renders against independent compositions, including midnight, New Year and leap day. All ten projects recompiled byte-for-byte in the release build.

Original Norulab code and artwork are released under MIT. External tools retain their own licences. [More designs](https://norulab.com/en/watch-faces/).

## More from Norulab

[Explore the Atelier collection](https://norulab.com/en/watch-faces/#atelier-15) or [ask about a custom design for a rectangular watch display](https://norulab.com/en/watch-faces/#watch-face-licensing).

**Free Garmin editions** · [Quai 08](https://norulab.com/en/watch-faces/garmin-collection/quai-08/) · [Balise](https://norulab.com/en/watch-faces/garmin-collection/balise/) · [Magnétique](https://norulab.com/garmin-watch-faces/magnetique/) · [Motel 59](https://norulab.com/garmin-watch-faces/motel-59/) · [Ligne de fuite](https://norulab.com/garmin-watch-faces/ligne-de-fuite/)

[Compare ten paid Garmin designs and see prices for France and Spain](https://norulab.com/en/watch-faces/#atelier-garmin) · [Check compatibility by watch model](https://norulab.com/en/watch-faces/garmin-collection/#finder)

**Wear OS 4+** · [Papier, a separate paid watch face](https://norulab.com/en/watch-faces/papier-wear-os/) · [Explore the Wear OS collection](https://norulab.com/en/watch-faces/wear-os/)
