document.getElementById('random').addEventListener('click', async () => {
    Log("Random Generators Button clicked!");
    await window.pywebview.api.random_gen();
});

document.getElementById('creativtools').addEventListener('click', async () => {
    Log("Creativ Tools Button clicked!");
    await window.pywebview.api.creativ_tools();
});

document.getElementById('organization').addEventListener('click', async () => {
    Log("Organization Button clicked!");
    await window.pywebview.api.organization();
});

document.getElementById('technology').addEventListener('click', async () => {
    Log("Technology Button clicked!");
    await window.pywebview.api.technology();
});

document.getElementById('games').addEventListener('click', async () => {
    Log("Games Button clicked!");
    await window.pywebview.api.games();
});