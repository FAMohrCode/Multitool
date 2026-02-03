function whenPywebviewReady() {
    return new Promise((resolve) => {
        if (window.pywebview?.api) {
            return resolve();
        }
        window.addEventListener('pywebviewready', () => resolve(), { once: true });
    });
}

addEventListener('DOMContentLoaded', async () => {
    const generateBtn = document.getElementById('generateBtn');
    const resultSpan = document.getElementById('result');

    await whenPywebviewReady();

    Log("Loading first and last names from API...");
    let firstNames = await window.pywebview.api.get_first_names();
    
    if (!Array.isArray(firstNames)) {
        _Error("Failed to load first names.", true, "Could not retrieve first names from the API.", true, 'random_gen');
        return;
    }

    Log("First names loaded successfully.");  

    Log("Loading last names from API...");
    let lastNames = await window.pywebview.api.get_last_names();

    if (!Array.isArray(lastNames)) {
        _Error("Failed to load last names.", true, "Could not retrieve last names from the API.", true, 'random_gen');
        return;
    }

    Log("Last names loaded successfully.");


    function generateRandomName() {
        const firstName = firstNames[Math.floor(Math.random() * firstNames.length)];
        const lastName = lastNames[Math.floor(Math.random() * lastNames.length)];
        return `${firstName} ${lastName}`;
    }

    generateBtn.addEventListener('click', () => {
        Log("Generate Name Button clicked!");
        const name = generateRandomName();
        resultSpan.textContent = name;
        Log(`Generated Name: ${name}`);
    });
}); 