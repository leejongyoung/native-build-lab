#include <windows.h>
#include <string>

static bool clicked = false;
static LRESULT CALLBACK receive(HWND window, UINT message, WPARAM w, LPARAM l) {
    if (message == WM_COMMAND && LOWORD(w) == 101 && HIWORD(w) == BN_CLICKED) {
        clicked = true;
        return 0;
    }
    return DefWindowProcW(window, message, w, l);
}

// Create real Win32 controls without requiring an interactive desktop.
int WINAPI WinMain(HINSTANCE instance, HINSTANCE, LPSTR, int) {
    WNDCLASSW wc{};
    wc.lpfnWndProc = receive;
    wc.hInstance = instance;
    wc.lpszClassName = L"NativeProbe";
    if (!RegisterClassW(&wc)) return 1;
    HWND window = CreateWindowW(wc.lpszClassName, L"Build test", WS_OVERLAPPEDWINDOW,
        0, 0, 320, 200, nullptr, nullptr, instance, nullptr);
    if (!window) return 2;
    const wchar_t* caption = L"\uD655\uC778";
    HWND button = CreateWindowW(L"BUTTON", caption, WS_VISIBLE | WS_CHILD | BS_PUSHBUTTON,
        12, 12, 120, 40, window, reinterpret_cast<HMENU>(101), instance, nullptr);
    wchar_t label[64]{};
    if (!button || !GetWindowTextW(button, label, 64) || std::wstring(label) != caption) return 3;
    SendMessageW(button, BM_CLICK, 0, 0);
    DestroyWindow(window);
    return clicked ? 0 : 4;
}
