(() => {
  const tierNames = ["Unrated","Bronze V","Bronze IV","Bronze III","Bronze II","Bronze I","Silver V","Silver IV","Silver III","Silver II","Silver I","Gold V","Gold IV","Gold III","Gold II","Gold I","Platinum V","Platinum IV","Platinum III","Platinum II","Platinum I","Diamond V","Diamond IV","Diamond III","Diamond II","Diamond I","Ruby V","Ruby IV","Ruby III","Ruby II","Ruby I","Master"];
  const set = (id, value) => { const node = document.getElementById(id); if (node) node.textContent = value; };
  fetch("/assets/data/solvedac.json?v=" + Date.now(), { cache: "no-store" })
    .then(response => { if (!response.ok) throw new Error("Profile data unavailable"); return response.json(); })
    .then(data => {
      const tier = data.tier === null ? "Unknown" : (tierNames[data.tier] || "Unknown");
      set("solvedac-tier", tier);
      set("solvedac-rating", Number(data.rating).toLocaleString("en-US"));
      set("solvedac-solved", Number(data.solvedCount).toLocaleString("en-US"));
      set("solvedac-class", String(data.class) + (data.classPlus ? "+" : ""));
      if (data.updatedAt) {
        const date = new Date(data.updatedAt);
        set("solvedac-updated", "UPDATED " + date.toISOString().slice(0,10) + " ↗");
      }
      set("solvedac-note", "Statistics provided by solved.ac.");
    })
    .catch(() => set("solvedac-note", "Profile statistics are temporarily unavailable."));
})();
