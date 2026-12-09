/**
 * One-off: add each planner's code to the 2027 Junior Science unit folder names,
 * e.g. "01 States of Matter and Particle Model" -> "01 States of Matter and Particle Model (AWR)".
 * Codes come from the Junior Science Overview 2027 (hybrid order).
 *
 * How to run: script.google.com > New project > paste this > Run > renameUnitFolders.
 * Folders that already have their code are skipped, so it is safe to run again.
 */
const UNIT_FOLDERS = [
  ["1T91rpOw8VLMDgkPjiYnbagX5mToKZS9T", "AWR"], ["1G6OAI3lUSeEuviWFN6UJq7qORXL55iJn", "KENH"],
  ["1k2kNYEkh-PRx7w33tlu4Xf-IdBNeEjaD", "KENH"], ["1XmvzbfDzGfSVs5qrxnGiq8d3nILjPj4X", "MORK"],
  ["1B06oxv1zLkq6YW3cA_EY45WFKEYhRqQi", "ROBU"], ["1qAXJFJghUBTHUaCAialpHo_w6I8WyBHB", "GCC"],
  ["1ZgvIHY-HBZnUdHXGdwwU_lpwZ0v9pd4h", "MCAJ"], ["1ANWpdd26uYpDtuTKooFOqx-n8hzG0LWm", "AWR"],
  ["1G6nAVHGMLgYH7pgETGY4ES6j9f_QI-jj", "SME"],  ["1vpGKatwful821uHNmY1Zd_o-1vlIRmXP", "SME"],
  ["1rt8gv37y8xerXJ_qhnW9Nr0J9fhSYDYX", "TEF"],  ["1HMR4XaCEQ-kYKskkYQ74wrYnsUsgR0fE", "GCC"],
  ["1Q7BifgTTqYppvHod8oe5BCOab7HUZLSF", "KENH"], ["1V0DTlGUohO5nR9BCCRwU_O9ljBG3TKU6", "GATA"],
  ["1cTm3N1JdERDs0LlIxR_pT4lWxK8FfnaQ", "DCG"],  ["1NV8q00ZR8u4ICIHm_SR7Flswe0dhw7_X", "MIMA"],
  ["1vqBY6POZ-5RQRsSzvtrOS3ATv-IMYpqp", "FRAJ"], ["1F8eAuhXQRY9-974FxVBay4OHHSJOO9Hs", "SRY"],
  ["1R2pUrYTCSz1UV3Nvbv6MGjQXX9Sryr2R", "DCG"],  ["11DFOnUpbtikXyPJmQsKdhzF2Px5c-Vq4", "MCAJ"],
  ["1GIdE9QduIVKkircvxQqMona9iuyDpLQ8", "DCG"],  ["17RaEMgUAdRd5j-_916XHwYd36n8zeVoP", "GATA"],
  ["1Ck26qRHBnaadTb6RmyOWyqofoodttwsB", "AEG"],  ["1PDeram5Mb3WDjkfHz18DZ14dRRNyOLue", "MORK"],
  ["1dYUQaj0PDUjxGOizM1O073NCCWEXIO8T", "ROBU"], ["1iSwfjO93iJeQpoWpkUnDuvSin-9qsliX", "GATA"],
  ["1JnG_o1rd-7cErUh1XIurDjOBdTdGDYYO", "GATA"], ["1dWVN7N9eDqDbfQ0avWmrgGuRB6RhfjzJ", "MORK"],
  ["14B0JmkYaNVeGRFO_Y5B81wQXzwscxfER", "MORK"], ["1IubDVz0No3H_9lNsEeVgvBeTlSie9WUM", "DCG"],
  ["1FruJA6ZltgHJsX3ibn_EOP8YRWnty_VQ", "KENH"], ["1XhM2-2gYrxUC31jYGnrOV4dgIsiTzEZM", "DOAL"],
];

function renameUnitFolders() {
  UNIT_FOLDERS.forEach(([id, code]) => {
    try {
      const f = DriveApp.getFolderById(id), name = f.getName().trim();
      if (name.indexOf("(" + code + ")") !== -1) { console.log("Already done: " + name); return; }
      f.setName(name + " (" + code + ")");
      console.log("Renamed: " + f.getName());
    } catch (e) { console.log("Could not rename " + id + ": " + e.message); }
  });
}
