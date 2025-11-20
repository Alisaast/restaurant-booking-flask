function selectTable(id) {
    // Зняти старий вибір
    document.querySelectorAll(".table, .vip-table")
        .forEach(t => t.classList.remove("selected"));

    // Підсвітити новий
    const chosen = document.querySelector(`[data-id='${id}']`);
    if (chosen) chosen.classList.add("selected");

    // Тип столика
    let num, type, max;

    if (id >= 101) {
        num = id - 100;
        type = "VIP";
        max = 10;
    } else if (id >= 1 && id <= 5) {
        num = id;
        type = "Малий";
        max = 4;
    } else if (id >= 6 && id <= 8) {
        num = id;
        type = "Горизонтальний";
        max = 6;
    } else if (id >= 9 && id <= 14) {
        num = id;
        type = "Вертикальний";
        max = 8;
    }

    // Вивести інформацію
    document.getElementById("infoTitle").innerText = `Ви обрали столик №${num}`;
    document.getElementById("infoType").innerText = `Тип: ${type}`;
    document.getElementById("infoMax").innerText = `Максимум осіб: ${max}`;
    document.getElementById("tableInfo").style.display = "block";

    // Зберегти вибір
    localStorage.setItem("selected_table", id);

    // Зберегти дату й час у localStorage
    const date = chosen.dataset.date;
    const time = chosen.dataset.time;

    localStorage.setItem("selected_date", date);
    localStorage.setItem("selected_time", time);

    document.getElementById("goBookingBtn").style.display = "inline-block";
}


function goToBooking() {
    const id = localStorage.getItem("selected_table");
    const date = localStorage.getItem("selected_date");
    const time = localStorage.getItem("selected_time");

    if (!id) {
        alert("Оберіть столик");
        return;
    }

    if (!date || !time) {
        alert("Сталася помилка: дата або час не передані.");
        return;
    }

    // Перехід з передачею параметрів
    window.location.href = `/booking?table=${id}&date=${date}&time=${time}`;
}
