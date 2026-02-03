document.getElementById('settings').addEventListener('click', async () => {
    Log("Settings Button clicked!");
    await window.pywebview.api.settings();

    window.location.href = "settings.html";
});