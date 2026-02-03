document.getElementById('exit').addEventListener('click', async () => {
    Log("Exit Button clicked!");
    await window.pywebview.api.exit();
});