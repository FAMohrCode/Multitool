addEventListener('DOMContentLoaded', () => {
    const securityLevel = document.getElementById('level');
    const generateBtn = document.getElementById('generateBtn');
    const resultSpan = document.getElementById('result');

    const lower = "abcdefghijklmnopqrstuvwxyz";
    const upper = "ABCDEFGHIJKLMNOPQRSTUVWXYZ";
    const numbers = "0123456789";
    const symbols = "!°^¹²§³$¼%&/()=?`+*~#'-_.:,;<>|@€½¬{[]}\\¸~’";

    function getConfig(level) {
        if (level <= 1) {
            return { length: 8, pools: [lower] };
        }
        if (level <= 3) {
            return { length: 12, pools: [lower, upper] };
        }
        if (level <= 6) {
            return { length: 16, pools: [lower, upper, numbers] };
        }
        if (level <= 8) {
            return { length: 20, pools: [lower, upper, numbers, symbols] };
        }
        return { length: 24, pools: [lower, upper, numbers, symbols] };
    }

    function pick(pool) {
        const idx = Math.floor(Math.random() * pool.length);
        return pool[idx];
    }

    function shuffle(arr) {
        for (let i = arr.length - 1; i > 0; i--) {
            const j = Math.floor(Math.random() * (i + 1));
            [arr[i], arr[j]] = [arr[j], arr[i]];
        }
        return arr;
    }

    function generatePassword(level) {
        const { length, pools } = getConfig(level);
        const allChars = pools.join("");

        // Guarantee at least one char from each pool
        const chars = pools.map((pool) => pick(pool));

        while (chars.length < length) {
            chars.push(pick(allChars));
        }

        return shuffle(chars).join("");
    }

    generateBtn.addEventListener('click', () => {
        Log("Generate Password Button clicked!");

        const level = Number(securityLevel.value);
        const password = generatePassword(level);
        resultSpan.textContent = password;
        Log(`Generated Password: ${password}`);
    });
});
