EXPERIMENTAL source port to native GMPI, not SDK3. No host or official SDK compilation was possible in the authoring environment. Build standalone, not inside sem_example. CMake >= 3.30, C++20.
cmake -S . -B build -A x64
cmake --build build --config Release
Use the .gmpi outputs, rescan SE 1.6. New IDs/category allow side-by-side testing without replacing old modules. Existing projects need manual reconnection. Test Diagnostic first: gain=1, sine -> normal and inverted outputs (opposite polarity). Then Phase Zero at 0, FIR at 0 (delayed), EQ gain=0, Sub with dry=10V (normalized 1), sub level=0. Keep playback low. Do not use in production before host validation. Preset browser not changed.
SDK source fetched at configure; override GMPI_SDK_REF with a known commit for reproducible builds.
