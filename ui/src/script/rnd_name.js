let firstNames = [];
let lastNames = [];

async function get_names() {
    Log("Loading first names from API...");
    firstNames = await window.pywebview.api.get_first_names();

    if (!Array.isArray(firstNames) || firstNames.length === 0) {
        _Error("Failed to load first names.", true, "No first names received.", true, "rnd_gen");
        return false;
    }

    Log("First names loaded successfully.");

    Log("Loading last names from API...");
    lastNames = await window.pywebview.api.get_last_names();

    if (!Array.isArray(lastNames) || lastNames.length === 0) {
        _Error("Failed to load last names.", true, "No last names received.", true, "rnd_gen");
        return false;
    }

    Log("Last names loaded successfully.");
    return true;
}

addEventListener("DOMContentLoaded", async () => {
    const generateBtn = document.getElementById("generateBtn");
    const resultSpan = document.getElementById("result");
    const nats = document.getElementById("nats");

    let stdNats = "us";

    await whenPywebviewReady();

    await window.pywebview.api.create_name_list(stdNats);
    await get_names();

    function generateRandomName() {
        if (!firstNames.length || !lastNames.length) {
            return "No names loaded";
        }

        const firstName = firstNames[Math.floor(Math.random() * firstNames.length)];
        const lastName = lastNames[Math.floor(Math.random() * lastNames.length)];
        return `${firstName} ${lastName}`;
    }

    generateBtn.addEventListener("click", async () => {
        Log("Generate Name Button clicked!");

        const inputNats = nats.value.trim();
        Log(`Input: ${inputNats}`);

        if (inputNats && inputNats !== stdNats) {
            Log("Generating new name list...");
            await window.pywebview.api.create_name_list(inputNats);
            await get_names();
            stdNats = inputNats;
        }

        const name = generateRandomName();
        resultSpan.textContent = name;
        Log(`Generated Name: ${name}`);
    });
});
