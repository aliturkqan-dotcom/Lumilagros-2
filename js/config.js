/* LUMİLAGROS 2.0 — tənzimləmələr.
   REJIM:
     "sinaq" → otaqlar "sinaq-8a", "sinaq-8b", "sinaq-8c" (əsas yarışa qarışmır)
     "yaris" → əsas yarış otaqları "8a", "8b", "8c"
   Əsl yarış günü yalnız bu sətri "yaris" edin. */
export const REJIM = "yaris";
export const TEAMS = ["8a", "8b", "8c"];
export const roomCode = c => (REJIM === "sinaq" ? "sinaq-" : "") + c;
/* Müəllim PIN-i burada açıq yazılmır — yalnız SHA-256 izi saxlanılır. */
export const TEACHER_SALT = "lumilagros-2|";
export const TEACHER_HASH = "ca290d1597f3ca630031f0e881bca1bfa7cfa9df313b1bedf244bbc15859f31d";
/* Bir şagirdin ala biləcəyi maksimum xal: 5 hissə × 10 + final 10 */
export const MAX_PTS = 60;
export const plausiblePts = (s, p, f, b) => Math.max(0, Math.min(+s || 0, 10 * Math.min(5, +p || 0) + (f ? 10 + 5 * Math.min(300, Math.max(0, Math.floor(+b || 0))) : 0)));
const LOCAL = /^(localhost|127\.0\.0\.1)$/.test(location.hostname);
export const DEV = LOCAL; // sınaq qarmaqları və ?db= yalnız lokal kompüterdə işləyir
export async function checkPin(pin) {
  try { const d = await crypto.subtle.digest("SHA-256", new TextEncoder().encode(TEACHER_SALT + String(pin).trim().toUpperCase()));
    return [...new Uint8Array(d)].map(b => b.toString(16).padStart(2, "0")).join("") === TEACHER_HASH; } catch (e) { return false; }
}

/* Personajların GLB modelləri (rəssam modelləri hazır olanda doldurun).
   Fayllar assets/models/ qovluğunda; animasiya adlarında idle, walk, run, jump, wave sözləri olmalıdır. Boş qalsa, prosedur model işləyir. */
export const GLB_MODELS = {
  // zeka: "assets/models/zeka.glb",
  // inam: "assets/models/inam.glb",
  // isiq: "assets/models/isiq.glb",
  // ugur: "assets/models/ugur.glb",
};
export const SLOGAN = "Zəka ilə düşün, inamla irəlilə, biliklə işıqlan, uğura çat!";
export const MOTTO = "Virtual dünya — gerçək yarış";
export const NATIONAL = "Azərbaycan şagirdlərinin yaradıcılığından doğan virtual dünya";
