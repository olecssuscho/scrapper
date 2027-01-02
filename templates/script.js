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
    for (const i of items) { // rechanged respose shema allowed me to go throught items and access them like atributes or [""]
        text = `${i["name"]} , ${i.price}\n`
        document.getElementById("output-box").textContent += text;
    }
}
