#include <iostream>
#include <string_view>
int main(int argc, char** argv) {
    if (argc != 2 || std::string_view(argv[1]) != "--json") {
        std::cerr << "Usage: probe-cli --json\n";
        return 2;
    }
    std::cout << "{\"status\":\"ready\",\"bits\":" << 8*sizeof(void*) << "}\n";
    return 0;
}
