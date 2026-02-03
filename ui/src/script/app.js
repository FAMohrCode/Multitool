async function Log(msg) {
    await window.pywebview.api.log(msg);
}

