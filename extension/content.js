function extractOpenEmail() {
    const subjectElement =
        document.querySelector("h2.hP") ||
        document.querySelector("h2");

    const senderElement =
        document.querySelector(".gD[email]");

    const visibleMessageBodies = Array.from(
        document.querySelectorAll(".a3s.aiL")
    ).filter(element => element.offsetParent !== null);

    const subject =
        subjectElement?.innerText?.trim() || "";

    const sender =
        senderElement?.getAttribute("email") ||
        senderElement?.innerText?.trim() ||
        "";

    const body = visibleMessageBodies
        .map(element => element.innerText.trim())
        .filter(text => text !== "")
        .join("\n\n");

    const links = [
        ...new Set(
            visibleMessageBodies.flatMap(element =>
                Array.from(
                    element.querySelectorAll("a[href]")
                ).map(link => link.href)
            )
        ),
    ];

    return {
        sender,
        subject,
        body,
        links,
    };
}


chrome.runtime.onMessage.addListener(
    (message, sender, sendResponse) => {
        if (message.type !== "EXTRACT_EMAIL") {
            return;
        }

        const email = extractOpenEmail();

        if (email.body === "") {
            sendResponse({
                success: false,
                error: "Open a Gmail message before analysing it.",
            });

            return;
        }

        sendResponse({
            success: true,
            email,
        });
    }
);