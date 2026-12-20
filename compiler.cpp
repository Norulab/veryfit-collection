#include "make_watch_face.h"
#include <filesystem>
#include <iostream>

int main(int argc, char **argv) {
    if (argc != 3) {
        std::cerr << "Usage: compiler dossier-projet sortie.iwf\n";
        return 2;
    }
    const auto source = std::filesystem::absolute(argv[1]);
    const auto output = std::filesystem::absolute(argv[2]);
    mkWatchFace builder;
    // CloudDialMake's default RGB565 menu entry supplies 0x85 to the packer.
    const auto length = builder.makeIwfFile(source.string() + "/", output.string(), FONT_FORMAT_ARGB565);
    return length > 1 && std::filesystem::exists(output) && std::filesystem::file_size(output) == length ? 0 : 1;
}
