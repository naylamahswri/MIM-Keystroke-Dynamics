const mode = document.getElementById("mode");
const userId = document.getElementById("userId");
const targetId = document.getElementById("targetId");

const typingInput = document.getElementById("typingInput");
const startBtn = document.getElementById("startBtn");
const resetBtn = document.getElementById("resetBtn");
const exportBtn = document.getElementById("exportBtn");

const statusText = document.getElementById("status");
const progressBar = document.getElementById("progressBar");
const progressText = document.getElementById("progressText");

const targetText = ".tie5Roanl";
const expectedKeys = [...targetText, "Enter"];
const storageKey = "mim-input-attempts";

const recordedAttempts = JSON.parse(
    localStorage.getItem(storageKey) ?? "[]"
);

let isRecording = false;
let keyEvents = [];
let attemptCount = 0;
let maxAttempts = 30;

function updateProgress() {
    const isRegistration = mode.value === "register";
    targetId.disabled = isRegistration;

    if (isRegistration) {
        targetId.value = userId.value;
        maxAttempts = 30;
    } else {
        maxAttempts = userId.value === targetId.value ? 10 : 5;
    }

    attemptCount = recordedAttempts.filter((attempt) =>
        attempt.mode === mode.value &&
        attempt.userId === userId.value &&
        attempt.targetId === targetId.value
    ).length;

    progressBar.max = maxAttempts;
    progressBar.value = attemptCount;
    progressText.textContent = `${attemptCount} / ${maxAttempts} Percobaan`;
}

function resetTyping() {
    isRecording = false;
    keyEvents = [];
    typingInput.value = "";
    typingInput.disabled = true;
    statusText.textContent = "Klik tombol Mulai untuk merekam.";
}

startBtn.addEventListener("click", () => {
    if (attemptCount >= maxAttempts) {
        statusText.textContent = "Target percobaan sudah tercapai.";
        return;
    }

    isRecording = true;
    keyEvents = [];
    typingInput.value = "";
    typingInput.disabled = false;
    typingInput.focus();

    statusText.textContent = `Ketik ${targetText}, lalu tekan Enter.`;
});

resetBtn.addEventListener("click", resetTyping);

for (const dropdown of [mode, userId, targetId]) {
    dropdown.addEventListener("change", () => {
        resetTyping();
        updateProgress();
    });
}

typingInput.addEventListener("keydown", (event) => {
    if (!isRecording) return;

    if (event.repeat) {
        event.preventDefault();
        return;
    }

    const isCharacter = event.key.length === 1;
    if (!isCharacter && event.key !== "Enter" && event.key !== "Backspace") {
        return;
    }

    if (event.key !== expectedKeys[keyEvents.length]) {
        event.preventDefault();
        isRecording = false;
        typingInput.disabled = true;
        statusText.textContent = "Urutan ketikan salah. Klik Mulai untuk mengulang.";
        return;
    }

    if (event.key === "Enter") {
        event.preventDefault();
    }

    keyEvents.push({
        key: event.key,
        code: event.code,
        down: event.timeStamp,
        up: null
    });
});

typingInput.addEventListener("keyup", (event) => {
    if (!isRecording) return;

    const pressedKey = keyEvents.find(
        (item) => item.code === event.code && item.up === null
    );

    if (!pressedKey) return;

    pressedKey.up = event.timeStamp;

    const allKeysReleased = keyEvents.every((item) => item.up !== null);
    if (keyEvents.length !== expectedKeys.length || !allKeysReleased) return;

    isRecording = false;
    typingInput.disabled = true;

    const attempt = {
        mode: mode.value,
        userId: userId.value,
        targetId: targetId.value,
        recordedAt: new Date().toISOString(),
        keys: keyEvents.map((item) => ({ ...item }))
    };

    try {
        const updatedAttempts = [...recordedAttempts, attempt];
        localStorage.setItem(storageKey, JSON.stringify(updatedAttempts));
    } catch (error) {
        statusText.textContent = "Rekaman gagal disimpan. Klik Mulai untuk mencoba lagi.";
        console.error(error);
        return;
    }

    recordedAttempts.push(attempt);
    updateProgress();
    statusText.textContent = "Ketikan valid dan tersimpan.";
    console.table(keyEvents);
});

exportBtn.addEventListener("click", () => {
    if (recordedAttempts.length === 0) {
        alert("Belum ada rekaman untuk diekspor.");
        return;
    }

    const dataUntukML = recordedAttempts.map((attempt) => {
        const isRegistration = attempt.mode === "register";

        return {
            pengetik: attempt.userId.toLowerCase(),
            mode: isRegistration ? "daftar" : "uji",
            akun: isRegistration ? null : attempt.targetId.toLowerCase(),
            tombol: attempt.keys.map(({ code, down, up }) => ({
                code,
                down,
                up
            }))
        };
    });

    const json = JSON.stringify(dataUntukML, null, 2);
    const file = new Blob([json], { type: "application/json" });
    const url = URL.createObjectURL(file);

    const link = document.createElement("a");
    link.href = url;
    link.download = "rekaman-ketikan-ml.json";
    link.click();

    setTimeout(() => URL.revokeObjectURL(url), 1000);
});

updateProgress();