const API_URL = "http://127.0.0.1:8000"

const submit = document.getElementById("submit")
const url = document.getElementById("URL")


submit.addEventListener("click", inputListener)


async function inputListener(event) {
    event.preventDefault();
    const items = await getData(url.value)
    await showItems(items)
}

async function getData(url) {
    items = await fetch(`${API_URL}/scr/list`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ "url": url })
    });

    if (!items.ok) { // items here are alredy response, True or false
        throw new Error(`response status ${items.status}`) // exact number 
    }

    const json_data = items.json()

    return await json_data
}


async function showItems(items) {
    for (i of Object.entries(items)) {
        text = `${i[0]} , ${i[1]}\n`
        document.getElementById("output-box").textContent += text;
    }
}
