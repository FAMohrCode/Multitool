async function Log(msg) {
    await window.pywebview.api.log(msg);
}

async function _Error(msg, alertUser = true, alertMsg = msg, loadPage = true, page = 'index') {
    await window.pywebview.api.error(msg);
    if (alertUser) {
        alert(alertMsg);
    }
    if (loadPage) {
        GoTo(page);
    }
}

function whenPywebviewReady() {
    return new Promise((resolve) => {
        if (window.pywebview?.api) {
            Log("Backend is ready.");
            return resolve();
        }
        window.addEventListener('pywebviewready', () => resolve(), { once: true });
    });
}


async function GoTo(page) {
    Log(`Navigating to ${page}.html page`);
    window.location.href = `${page}.html`;
}
