const form = document.getElementById("wordForm");
const input = document.getElementById("wordInput");
const turn = document.getElementById("turn");
const message = document.getElementById("message");
const wordList = document.getElementById("wordList");
const restartButton = document.getElementById("restartButton");
const playButton = form.querySelector('button[type="submit"]');

let previousWord = "";
let currentPlayer = 1;
const usedWords = new Set();

function updateTurn() {
  if (previousWord === "") {
    turn.textContent = `Player ${currentPlayer}'s turn — enter any word to start.`;
  } else {
    const requiredLetter = previousWord[previousWord.length - 1];
    turn.textContent = `Player ${currentPlayer}'s turn — start with "${requiredLetter}".`;
  }
}

form.addEventListener("submit", async function (event) {
  event.preventDefault();

  const word = input.value.trim().toLowerCase();

  if (!/^[a-z]+$/.test(word)) {
    message.textContent = "Please enter a word using letters only.";
    return;
  }

  if (usedWords.has(word)) {
    message.textContent = "That word has already been used.";
    return;
  }

  if (
    previousWord !== "" &&
    word[0] !== previousWord[previousWord.length - 1]
  ) {
    message.textContent =
      `Your word must start with "${previousWord[previousWord.length - 1]}".`;
    return;
  }

  playButton.disabled = true;
  message.textContent = "Checking the dictionary...";

  try {
    const response = await fetch(
      `https://api.dictionaryapi.dev/api/v2/entries/en/${encodeURIComponent(word)}`
    );

    if (response.status === 404) {
      message.textContent = "That word wasn't found in the dictionary.";
      return;
    }

    if (!response.ok) {
      throw new Error("Dictionary service error");
    }
  } catch (error) {
    message.textContent = "Couldn't check the word. Check your internet and try again.";
    return;
  } finally {
    playButton.disabled = false;
  }

  const item = document.createElement("li");
  item.textContent = word;
  wordList.appendChild(item);

  usedWords.add(word);
  previousWord = word;
  currentPlayer = currentPlayer === 1 ? 2 : 1;

  message.textContent = `"${word}" accepted!`;
  input.value = "";
  updateTurn();
  input.focus();
});

restartButton.addEventListener("click", function () {
  previousWord = "";
  currentPlayer = 1;
  usedWords.clear();
  wordList.innerHTML = "";
  message.textContent = "";
  updateTurn();
  input.focus();
});

updateTurn();