const API_URL =
    "http://127.0.0.1:8000/analyse-hybrid";


const analyseButton = document.getElementById(
    "analyse-button"
);

const scanGmailButton = document.getElementById(
    "scan-gmail-button"
);

const statusElement = document.getElementById(
    "status"
);

const resultElement = document.getElementById(
    "result"
);


analyseButton.addEventListener(
    "click",
    analyseEmail
);

scanGmailButton.addEventListener(
    "click",
    extractAndAnalyseGmail
);


async function extractAndAnalyseGmail() {
    statusElement.textContent =
        "Reading the open Gmail email...";

    resultElement.hidden = true;

    const tabs = await chrome.tabs.query({
        active: true,
        currentWindow: true,
    });

    const activeTab = tabs[0];

    if (
        !activeTab ||
        !activeTab.url?.startsWith(
            "https://mail.google.com/"
        )
    ) {
        statusElement.textContent =
            "Open Gmail and select an email first.";

        return;
    }

    chrome.tabs.sendMessage(
        activeTab.id,
        {
            type: "EXTRACT_EMAIL",
        },
        response => {
            if (chrome.runtime.lastError) {
                statusElement.textContent =
                    "Refresh Gmail after reloading the extension.";

                return;
            }

            if (!response?.success) {
                statusElement.textContent =
                    response?.error ||
                    "Could not read the open email.";

                return;
            }

            const email = response.email;

            document.getElementById(
                "sender"
            ).value = email.sender;

            document.getElementById(
                "subject"
            ).value = email.subject;

            document.getElementById(
                "body"
            ).value = email.body;

            document.getElementById(
                "links"
            ).value = email.links.join("\n");

            analyseEmail();
        }
    );
}


async function analyseEmail() {
    const sender = document
        .getElementById("sender")
        .value
        .trim();

    const subject = document
        .getElementById("subject")
        .value
        .trim();

    const body = document
        .getElementById("body")
        .value
        .trim();

    const linksText = document
        .getElementById("links")
        .value;

    const links = linksText
        .split("\n")
        .map(link => link.trim())
        .filter(link => link !== "");

    if (body === "") {
        statusElement.textContent =
            "Please enter an email body.";

        resultElement.hidden = true;

        return;
    }

    statusElement.textContent =
        "Analysing email...";

    resultElement.hidden = true;

    const requestBody = {
        sender,
        subject,
        body,
        links,
    };

    try {
        const response = await fetch(
            API_URL,
            {
                method: "POST",

                headers: {
                    "Content-Type": "application/json",
                },

                body: JSON.stringify(requestBody),
            }
        );

        if (!response.ok) {
            throw new Error(
                `API returned status ${response.status}`
            );
        }

        const result = await response.json();

        displayResult(result);

        statusElement.textContent = "";
    } catch (error) {
        console.error(error);

        statusElement.textContent =
            "Could not connect to PhishGuard. " +
            "Check that FastAPI is running.";
    }
}


function displayResult(result) {
    document.getElementById(
        "risk-score"
    ).textContent =
        `${result.final_risk_score}/100`;

    document.getElementById(
        "rule-score"
    ).textContent =
        `${result.rule_score}/100`;

    document.getElementById(
        "ml-score"
    ).textContent =
        `${result.ml_score}/100`;

    const classificationElement =
        document.getElementById(
            "classification"
        );

    classificationElement.textContent =
        `${result.classification.toUpperCase()} RISK`;

    classificationElement.className =
        `badge ${result.classification}`;

    const indicatorsList =
        document.getElementById(
            "indicators"
        );

    indicatorsList.innerHTML = "";

    if (result.indicators.length === 0) {
        const listItem =
            document.createElement("li");

        listItem.textContent =
            "No rule-based indicators detected.";

        indicatorsList.appendChild(
            listItem
        );
    } else {
        result.indicators.forEach(
            indicator => {
                const listItem =
                    document.createElement("li");

                listItem.textContent =
                    indicator;

                indicatorsList.appendChild(
                    listItem
                );
            }
        );
    }

    resultElement.hidden = false;
}