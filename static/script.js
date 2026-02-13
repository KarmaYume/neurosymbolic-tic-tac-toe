let board = ["", "", "", "", "", "", "", "", ""];
let gameOver = false;

function renderBoard() {

    console.log("Board State:", board);

    const boardDiv = document.getElementById("board");
    boardDiv.innerHTML = "";

    board.forEach((cell, i) => {
        const square = document.createElement("div");
        square.className = "square";
        square.innerText = cell;
        square.onclick = () => playerMove(i);
        boardDiv.appendChild(square);
    });
}

function playerMove(i) {

    if (board[i] !== "" || gameOver) return;

    board[i] = "X";
    renderBoard();

    fetch("/ai_move", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({ board: board })
    })
    .then(res => res.json())
    .then(data => {

        console.log("Server Response:", data);

        if (data.move === -1) {
            document.getElementById("reason").innerText = data.reason;
            gameOver = true;
            return;
        }

        board[data.move] = "O"; 
        document.getElementById("reason").innerText = data.reason;
        renderBoard();
    });
}

function resetGame() {

    console.log("RESET CLICKED");

    board = ["", "", "", "", "", "", "", "", ""];
    gameOver = false;

    document.getElementById("reason").innerText = "";

    renderBoard();
}

renderBoard();

