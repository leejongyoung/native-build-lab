#include <QApplication>
#include <QPushButton>
#include <QTimer>
int main(int argc, char** argv) {
    QApplication app(argc, argv);
    const auto caption = QString::fromUtf8("\uD655\uC778");
    QPushButton button(caption);
    bool clicked = false;
    QObject::connect(&button, &QPushButton::clicked, [&] {
        clicked = button.text() == caption && !button.grab().isNull();
        app.quit();
    });
    button.show();
    QTimer::singleShot(80, &button, &QPushButton::click);
    QTimer::singleShot(5000, &app, &QApplication::quit);
    app.exec();
    return clicked ? 0 : 1;
}
