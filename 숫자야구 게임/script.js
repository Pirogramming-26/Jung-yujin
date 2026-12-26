let attempt = 9;
let numbers = [];

const left = document.getElementById("attempts");
left.textContent = attempt;

while (numbers.length < 3) {
    const n = Math.floor(Math.random() * 10);
    if (!numbers.includes(n)) {
        numbers.push(n);
    }
}

document.getElementById("number1").value = "";
document.getElementById("number2").value = "";
document.getElementById("number3").value = "";
document.getElementById("results").innerHTML = "";

function check_numbers() {
    const boxinput1 = document.getElementById("number1");
    const boxinput2 = document.getElementById("number2");
    const boxinput3 = document.getElementById("number3");

    const box1 = boxinput1.value;
    const box2 = boxinput2.value;
    const box3 = boxinput3.value;

    if (box1 === "" || box2 === "" || box3 === "") {
        boxinput1.value = "";
        boxinput2.value = "";
        boxinput3.value = "";
        return;
    }

    let guess = [Number(box1), Number(box2), Number(box3)];
    let strike = 0; let ball = 0;
    for (let i = 0; i < 3; i++) {
        if (guess[i] == numbers[i]) {
            strike++;
        } else if (guess[i] === numbers[0] || guess[i] === numbers[1] || guess[i] === numbers[2]) {
            ball++;
        }
    }

    let result = "";

    if (strike === 0 && ball === 0) {
        result = `<span class="num-result out">O</span>`;
    } else {
        result = `${strike} <span class="num-result strike">S</span> ${ball} <span class="num-result ball">B</span>`;
    }

    const display = document.getElementById("results");
    display.style.width = "100%";
    display.innerHTML += `
        <div class="check-result" style="justify-content: space-between;">
            <div class="left">${box1} ${box2} ${box3}</div>
            <div>:</div>
            <div class="right">${result}</div>
        </div>`;

    attempt--;
    left.textContent = attempt;

    boxinput1.value = "";
    boxinput2.value = "";
    boxinput3.value = "";

    const resultImg = document.getElementById("game-result-img");
    const button = document.querySelector(".submit-button");

    if (strike === 3) {
        resultImg.src = "success.png";
        button.disabled = true;
    } else if (attempt === 0) {
        resultImg.src = "fail.png";
        button.disabled = true;
    }
}