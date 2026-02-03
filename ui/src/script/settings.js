const volume = document.getElementById('volume');
const volumeValue = document.getElementById('volumeValue');
const animations = document.getElementById('animations');
const darkMode = document.getElementById('darkMode');
const language = document.getElementById('language');
const saveBtn = document.getElementById('saveBtn');

async function js_log(msg) {
    if (window.pywebview?.api?.log) {
        await window.pywebview.api.log(msg);
    }
}

// Save
async function saveSettings() {
    js_log("Save Button clicked!");

    const settings = {
        volume: volume.value,
        animations: animations.checked,
        darkMode: darkMode.checked,
        language: language.value
    };
    localStorage.setItem('settings', JSON.stringify(settings));

    await window.pywebview.api.set_settings(settings);

    //alert('Einstellungen gespeichert!');
}

saveBtn.addEventListener('click', saveSettings);
