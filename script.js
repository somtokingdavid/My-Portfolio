const texts = [
    "I am Somto Kingdavid... Founder And CEO of BLOSSOM DEFENSE TECH",
    "Welcome to BLOSSOM DEFENSE TECH",
    "A PLACE WHERE WE RESTORE BALANCE TO OUR NATION"
];

const typingElement = document.getElementById("type");

if (typingElement) {
    let textIndex = 0;
    let characterIndex = 0;
    let deleting = false;

    function typingEffect() {
        const currentText = texts[textIndex];

        if (!deleting) {
            characterIndex++;

            typingElement.textContent =
                currentText.substring(0, characterIndex);

            if (characterIndex === currentText.length) {
                deleting = true;
                setTimeout(typingEffect, 1800);
                return;
            }

            setTimeout(typingEffect, 70);

        } else {
            characterIndex--;

            typingElement.textContent =
                currentText.substring(0, characterIndex);

            if (characterIndex === 0) {
                deleting = false;
                textIndex = (textIndex + 1) % texts.length;

                setTimeout(typingEffect, 500);
                return;
            }

            setTimeout(typingEffect, 35);
        }
    }

    typingEffect();
}