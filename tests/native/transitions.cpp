// Exercise the real event loop against a loose scene without game assets.
#define GFLVN_NATIVE_TEST
#define main gflvn_main
#include "main.cpp"
#undef main
#include <cassert>

int main() {
    SDL_setenv("SDL_VIDEODRIVER", "dummy", 1);
    SDL_setenv("SDL_AUDIODRIVER", "dummy", 1);

    const auto root = fs::temp_directory_path() / ("gflvn-" + std::to_string(SDL_GetPerformanceCounter()));
    fs::create_directory(root);
    std::ofstream(root / "manifest.json") << "{}";
    const auto scene = (root / "test.json").string();
    std::ofstream(scene) << R"({"events":[{"t":"bg","delay_ms":3000,"id":""},{"t":"end"}]})";
    auto key = [](SDL_Keycode sym) {
        SDL_Event press{};
        press.type = SDL_KEYDOWN;
        press.key.keysym.sym = sym;
        assert(SDL_PushEvent(&press) == 1);
    };
    {
        Player player(root.string());
        player.setup();
        auto check = [&](SDL_Event event, int expected) {
            player.loadScene(scene);
            assert(SDL_PushEvent(&event) == 1);
            const auto start = SDL_GetTicks();
            assert(player.run() == expected);
            assert(SDL_GetTicks() - start < 1500);
        };
        SDL_Event event{};
        event.type = SDL_CONTROLLERBUTTONDOWN;
        event.cbutton.button = SDL_CONTROLLER_BUTTON_START;
        check(event, -2);
        event.cbutton.button = SDL_CONTROLLER_BUTTON_A;
        check(event, 0);
        event.type = SDL_QUIT;
        check(event, -1);
        // RE keeps the no-search menu: direct confirm still selects the row.
        key(SDLK_DOWN);
        key(SDLK_RETURN);
        assert(player.pickScene({"Alpha", "Charlie", "Bravo"}) == 1);
    }
    const auto pref = root;
    std::ofstream(pref / "progress.json") << R"({"version":1,"started":["old"],"read":["old"]})";
    std::ofstream(scene) << R"({"id":"story","events":[{"t":"night","on":true},
        {"t":"choice","options":["West","East"]},
        {"t":"say","gate":1,"text":["Wrong branch"]},
        {"t":"say","gate":2,"text":["First","Second"]},{"t":"end"}]})";
    {
        Player first(root.string());
        first.setup();
        first.loadScene(scene);
        key(SDLK_DOWN);
        key(SDLK_RETURN);
        key(SDLK_b);
        key(SDLK_SPACE);
        key(SDLK_SPACE);
        key(SDLK_ESCAPE);
        assert(first.run() == -2);
        assert(first.favorite("story"));
    }
    const auto saved = gflvn::readSave((pref / "resume.json").string());
    assert(saved.at("page") == 1 && saved.at("branch") == 2 && saved.at("event") == 3 && saved.at("night") == true);
    {
        Player second(root.string());
        second.setup();
        assert(second.resumeId() == "story" && second.favorite("story"));
        second.loadScene(scene, true);
        key(SDLK_b);
        key(SDLK_SPACE);
        key(SDLK_SPACE);
        assert(second.run() == 0);
        assert(!second.favorite("story") && second.resumeId().empty());
    }
    const auto data = gflvn::readSave((pref / "progress.json").string());
    assert(data.at("read") == json::array({"old","story"}));
    assert(gflvn::readSave((pref / "resume.json").string()).empty());
    // Exercise a multipage line at two sizes. The checkpoint must stay at
    // or before the first unread word when the layout changes.
    std::string words;
    for (int i = 0; i < 80; ++i) words += "reading ";
    std::ofstream(scene) << json{{"id", "long"}, {"events", json::array({
        json{{"t", "say"}, {"text", json::array({words})}}, json{{"t", "end"}}
    })}};
    {
        Player reader(root.string());
        reader.setup();
        reader.loadScene(scene);
        key(SDLK_SPACE); key(SDLK_SPACE); key(SDLK_ESCAPE);
        assert(reader.run() == -2);
        for (int i = 0; i < 4; ++i) key(SDLK_RIGHT);
        for (int row = 1; row < 7; ++row) {
            key(SDLK_DOWN);
            key(row == 3 ? SDLK_LEFT : SDLK_RIGHT);
        }
        key(SDLK_ESCAPE);
        assert(reader.showSettings());
    }
    const auto original = gflvn::readSave((pref / "resume.json").string());
    assert(original.at("page") == 1 && original.at("offset") > 0);
    const auto config = gflvn::readSave((pref / "progress.json").string()).at("settings");
    assert(config.at("music") == 40 && config.at("effects") == 60);
    assert(config.at("speed") == 2 && config.at("fontSize") == 28 && config.at("autoSpeed") == 2);
    assert(config.at("contrast") == true && config.at("reduced") == true);
    {
        Player reader(root.string());
        reader.setup();
        reader.loadScene(scene, true);
        key(SDLK_ESCAPE);
        assert(reader.run() == -2);
    }
    const auto reflowed = gflvn::readSave((pref / "resume.json").string());
    assert(reflowed == original);
    {
        Player reader(root.string());
        reader.setup();
        reader.loadScene(scene, true);
        key(SDLK_SPACE); key(SDLK_SPACE); key(SDLK_ESCAPE);
        assert(reader.run() == -2);
    }
    const auto next = gflvn::readSave((pref / "resume.json").string());
    // Each page of this fixture holds the same number of identical words.
    const int pageLength = next.at("offset").get<int>() / next.at("page").get<int>();
    assert(next.at("offset") > original.at("offset"));
    assert(next.at("offset").get<int>() - pageLength <= original.at("offset").get<int>());
    assert(pageLength < original.at("offset").get<int>());
    assert(gflvn::readSave((pref / "progress.json").string()).at("settings") == config);
    {
        Player reader(root.string());
        reader.setup();
        key(SDLK_r); key(SDLK_ESCAPE);
        assert(reader.showSettings());
    }
    assert(gflvn::readSave((pref / "progress.json").string()).at("settings") == gflvn::ReaderSettings{}.serialize());
    // Touch the rendered left/right buttons, level strip and toggles. A gap
    // between rows or a tap on a label must not adjust a setting.
    auto tap = [](int x, int y) {
        SDL_Event e{};
        e.type = SDL_MOUSEBUTTONDOWN;
        e.button.button = SDL_BUTTON_LEFT;
        e.button.x = x;
        e.button.y = y;
        assert(SDL_PushEvent(&e) == 1);
    };
    {
        Player reader(root.string());
        reader.setup();
        tap(305, 123); tap(535, 173); tap(535, 148); tap(93, 223);
        tap(416, 273); tap(535, 323); tap(500, 373); tap(500, 423);
        tap(820, 50); key(SDLK_ESCAPE);
        assert(reader.showSettings());
    }
    const auto touch = gflvn::readSave((pref / "progress.json").string()).at("settings");
    assert(touch.at("fontSize") == 18 && touch.at("speed") == 2 && touch.at("autoSpeed") == 1);
    assert(touch.at("music") == 80 && touch.at("effects") == 60);
    assert(touch.at("contrast") == true && touch.at("reduced") == true);
    SDL_FlushEvents(SDL_KEYDOWN, SDL_KEYUP);
    {
        Player reader(root.string());
        reader.setup();
        tap(814, 490); tap(820, 50); key(SDLK_ESCAPE);
        assert(reader.showSettings());
    }
    assert(gflvn::readSave((pref / "progress.json").string()).at("settings") == gflvn::ReaderSettings{}.serialize());
    fs::remove_all(root);
}
