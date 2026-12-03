from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from skills.story_writer import build_story
from skills.scene_builder import build_scenes_visuals
from skills.voice_caster import assign_voices
from skills.video_packager import package_video_plan

app = FastAPI(title="AI Video Cloud Studio")


class GenerateRequest(BaseModel):
    topic: str
    duration_minutes: int = 12
    aspect_ratio: str = "16:9"


@app.get("/", response_class=HTMLResponse)
def studio_ui():
    return """
    <!DOCTYPE html>
    <html lang="uz">
    <head>
      <meta charset="UTF-8" />
      <meta name="viewport" content="width=device-width, initial-scale=1.0" />
      <title>AI Animatsion Video Studiyasi (Cloud)</title>
      <style>
        body { font-family: Arial, sans-serif; background: #0f172a; color: #f8fafc; margin: 0; padding: 24px; }
        .wrap { max-width: 920px; margin: 0 auto; }
        .card { background: #1e293b; border-radius: 12px; padding: 20px; margin-bottom: 18px; border: 1px solid #334155; }
        h1 { margin-top: 0; font-size: 24px; }
        label { display: block; margin-top: 12px; font-weight: bold; color: #cbd5e1; }
        input, select { width: 100%; padding: 10px; margin-top: 6px; border-radius: 8px; border: 1px solid #475569; background: #0f172a; color: #fff; box-sizing: border-box; }
        button { margin-top: 16px; background: #2563eb; color: #fff; border: none; padding: 12px 20px; border-radius: 8px; font-size: 15px; font-weight: bold; cursor: pointer; }
        button:hover { background: #1d4ed8; }
        .scene { background: #0f172a; border-left: 4px solid #38bdf8; padding: 12px 14px; border-radius: 8px; margin-top: 10px; }
        .badge { display: inline-block; background: #334155; color: #93c5fd; padding: 3px 8px; border-radius: 6px; font-size: 12px; margin-right: 6px; }
      </style>
    </head>
    <body>
      <div class="wrap">
        <div class="card">
          <h1>AI Animatsion Video Studiyasi (GitHub + Render Cloud)</h1>
          <p>Bitta buyruq bilan ssenariy, rollar, personaj/muhit va ovoz taqsimotini shakllantirish darsi uchun demo panel.</p>
          <label>Video mavzusi</label>
          <input id="topic" value="Sirli shahar va kelajak roboti sarguzashti" />

          <label>Davomiyligi (daqiqa)</label>
          <input id="duration" type="number" value="12" min="6" max="15" />

          <label>Format (YouTube / Instagram)</label>
          <select id="ratio">
            <option value="16:9">YouTube (16:9 gorizontal)</option>
            <option value="9:16">Instagram / Reels (9:16 vertikal)</option>
          </select>

          <button onclick="runPipeline()">Skillarni ishga tushirish (1 buyruq)</button>
        </div>

        <div id="result" class="card" style="display:none;"></div>
      </div>

      <script>
        async function runPipeline() {
          const box = document.getElementById("result");
          box.style.display = "block";
          box.innerHTML = "<p>Skillar ishlamoqda (ssenariy -> sahna/muhit -> ovoz -> paket)...</p>";

          const payload = {
            topic: document.getElementById("topic").value,
            duration_minutes: parseInt(document.getElementById("duration").value || "12", 10),
            aspect_ratio: document.getElementById("ratio").value
          };

          const res = await fetch("/api/generate-plan", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify(payload)
          });
          const data = await res.json();

          let html = `<h2>${data.project_title}</h2>
            <p><span class="badge">Format: ${data.format}</span>
               <span class="badge">Sahnalar soni: ${data.total_scenes}</span></p>`;

          for (const s of data.scenes) {
            html += `<div class="scene">
              <strong>${s.scene_number}-sahna</strong>
              <span class="badge">Rol: ${s.role}</span>
              <span class="badge">Ovoz: ${s.voice}</span>
              <p><strong>Matn:</strong> ${s.narration}</p>
              <p><strong>Personaj:</strong> ${s.character_spec}</p>
              <p><strong>Joy / Muhit:</strong> ${s.environment_spec}</p>
            </div>`;
          }
          box.innerHTML = html;
        }
      </script>
    </body>
    </html>
    """


@app.post("/api/generate-plan")
def generate_plan(req: GenerateRequest):
    story = build_story(req.topic, req.duration_minutes)
    visuals = build_scenes_visuals(story, req.aspect_ratio)
    voiced = assign_voices(visuals)
    return package_video_plan(req.topic, req.aspect_ratio, voiced)
