// Greeting endpoint of a small Express app (test fixture for SecMentor CT02)
const express = require("express");
const app = express();

app.get("/greet", (req, res) => {
  const name = req.query.name || "visitor";
  res.send("<h1>Hello " + name + "</h1><p>Welcome back!</p>");
});

app.listen(3000, () => console.log("Listening on http://localhost:3000"));
