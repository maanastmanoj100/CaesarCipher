const UPPERCASE = "ABCDEFGHIJKLMNOPQRSTUVWXYZ";
const LOWERCASE = "abcdefghijklmnopqrstuvwxyz";
const SIZE = 26;

function shift(ch, key) {
  if (UPPERCASE.includes(ch)) {
    return UPPERCASE[((UPPERCASE.indexOf(ch) + key) % SIZE + SIZE) % SIZE];
  }
  if (LOWERCASE.includes(ch)) {
    return LOWERCASE[((LOWERCASE.indexOf(ch) + key) % SIZE + SIZE) % SIZE];
  }
  return ch;
}

function encrypt(text, key) {
  return [...text].map(c => shift(c, key)).join("");
}

function decrypt(text, key) {
  return [...text].map(c => shift(c, -key)).join("");
}

document.getElementById("enc-btn").addEventListener("click", () => {
  const text = document.getElementById("enc-input").value;
  const key = parseInt(document.getElementById("enc-key").value, 10);
  const out = document.getElementById("enc-output");
  try {
    if (!Number.isInteger(key) || key < -25 || key > 26) throw new Error("Key must be -25 to 26");
    out.value = encrypt(text, key);
  } catch (e) {
    out.value = "Error: " + e.message;
  }
});

document.getElementById("dec-btn").addEventListener("click", () => {
  const text = document.getElementById("dec-input").value;
  const key = parseInt(document.getElementById("dec-key").value, 10);
  const out = document.getElementById("dec-output");
  try {
    if (!Number.isInteger(key) || key < -25 || key > 26) throw new Error("Key must be -25 to 26");
    out.value = decrypt(text, key);
  } catch (e) {
    out.value = "Error: " + e.message;
  }
});
