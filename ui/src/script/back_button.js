document.getElementById('back').addEventListener('click', async () => {
    Log("Back Button clicked!");
    await window.pywebview.api.back();

    window.location.href = "index.html";
});