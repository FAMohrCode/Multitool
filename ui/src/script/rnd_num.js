addEventListener('DOMContentLoaded', () => {
    const minInput = document.getElementById('minValue');
    const maxInput = document.getElementById('maxValue');
    const generateBtn = document.getElementById('generateBtn');
    const resultSpan = document.getElementById('result');

    function getRandomInt(min, max) {
        min = Math.ceil(min);
        max = Math.floor(max);
        return Math.floor(Math.random() * (max - min + 1)) + min;
    }

    generateBtn.addEventListener('click', () => {
        Log("Generate Random Number Button clicked!");

        const min = parseInt(minInput.value, 10);
        const max = parseInt(maxInput.value, 10);

        if (isNaN(min) || isNaN(max) || min > max) {
            resultSpan.textContent = 'Invalid input';
            return;
        }

        const randomNum = getRandomInt(min, max);
        resultSpan.textContent = randomNum;
        Log(`Generated Random Number: ${randomNum}`);
    });
});