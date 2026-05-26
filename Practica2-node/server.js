const express = require("express");
const app = express();
const PORT = process.env.PORT || 3000;

app.get("/", (req, res) => {
    res.json({ mensaje: "Practica 2: Node.js con Docker", status: "ok" });
});

app.get("/health", (req, res) => {
    res.json({ estado: "saludable", timestamp: new Date().toISOString() });
});

app.listen(PORT, () => {
    console.log(`Servidor corriendo en puerto ${PORT}`);
});
