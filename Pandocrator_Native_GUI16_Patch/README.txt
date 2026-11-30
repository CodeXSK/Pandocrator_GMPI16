Pandocrator Native GUI SE16 — experimental source patch

Do NOT replace the repository root CMakeLists.txt or the working DSP modules.
1. Upload the entire NativeGui16 folder to the root of your existing repository.
2. In GitHub Code > Add file > Create new file, enter .github/workflows/build-native-gui.yml.
3. Paste the contents of the supplied build-native-gui.yml and commit.
4. Actions > Build Native GUI SE16 > Run workflow.
5. Download the Windows native-gui artifact, extract modules.tar.gz, install .gmpi files alongside working DSP modules.
6. In a new SE1.6 project, insert GUI Diagnostic (GMPI16) from Pandocrator GMPI16. It should show a teal rectangle with a white cross. Then try Modern Dropdown (GMPI16) with Show Header=1, and Advanced Preset Browser (GMPI16) with Header Mode=1 or Show Browser=1. Use corresponding GMPI16 outside layers and toggle if needed.

New module IDs, unchanged pin IDs/types. Old modules and old projects remain intact. Wide string transport follows existing XML string convention; host behavior still needs verification. No change to native DSP. Native GMPI and gmpi_ui fetched from origin/main; local full SDK fetch was unavailable, so no verified Windows/macOS compilation or host rendering. Portable model tests run locally; see MODEL_TESTS.txt. No binary included.
