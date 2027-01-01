const maxSpeed = 300;
const ns = "http://www.w3.org/2000/svg";

for (let speed = 0; speed <= maxSpeed; speed += 10) {

    const angle = speed / maxSpeed * Math.PI;

    const x = 200 - Math.cos(angle) * 165;
    const y = 200 - Math.sin(angle) * 165;

    const major = speed % 50 === 0;
    const radius = major ? 150 : 158;

    const tick = document.createElementNS(ns, "line");

    tick.setAttribute("x1", x);
    tick.setAttribute("y1", y);

    tick.setAttribute("x2", 200 - Math.cos(angle) * radius);
    tick.setAttribute("y2", 200 - Math.sin(angle) * radius);

    tick.setAttribute("stroke", "white");
    tick.setAttribute("stroke-width", major ? 3 : 1);

    document.getElementById("ticks").appendChild(tick);

    if (major) {
        const text = document.createElementNS(ns, "text");

        text.setAttribute("x", 200 - Math.cos(angle) * 130);
        text.setAttribute("y", 200 - Math.sin(angle) * 130);
        text.setAttribute("fill", "white");
        text.setAttribute("text-anchor", "middle");
        text.setAttribute("dominant-baseline", "middle");

        text.textContent = speed;

        document.getElementById("numbers").appendChild(text);
    }
}

eel.expose(updateSpeedometer);

function updateSpeedometer(angle, speed) {
    setAngle(angle);

    document.getElementById("speedText").textContent = speed;
}

function setAngle(angle,speed){
    updateSpeedometer(angle,speed)
}
