import express from "express";
import axios from "axios";

const app = express();
app.use(express.json());

const PORT = process.env.PORT || 9001;
const SERVICE_B_URL = process.env.SERVICE_B_URL || "http://localhost:9002";

app.get("/health", (_req, res) => res.json({ status: "ok", service: "service-a-node" }));

app.post("/stepA", async (req, res) => {
  try {
    const { message, trace = [] } = req.body || {};
    if (typeof message !== "string") {
      return res.status(400).json({ error: "message must be string" });
    }
    const transformed = message.toUpperCase();
    const payload = { message: transformed, trace: [...trace, "A"] };

    // relais vers B
    const r = await axios.post(`${SERVICE_B_URL}/stepB`, payload, { timeout: 10000 });
    res.status(r.status).json(r.data);
  } catch (e) {
    res.status(502).json({ error: `relay to B failed: ${e.message || e}` });
  }
});

app.listen(PORT, () => console.log(`service A listening on ${PORT}`));
