const PhantomTheme = {
  mode: "dark-ops",
  glow: true,
  warnings: [
    "[mock] anomaly spike detected",
    "[mock] sandbox trace delayed",
    "[mock] ghost packet mirrored"
  ],
  renderLine(line) {
    const stamp = new Date().toISOString();
    return `${stamp} :: ${line}`;
  }
};

function fakeMatrixFeed(limit = 12) {
  let out = [];
  for (let i = 0; i < limit; i++) {
    const token = Math.random().toString(16).slice(2, 10).toUpperCase();
    out.push(PhantomTheme.renderLine(`SIG_${token}_NOOP`));
  }
  return out;
}

console.log(fakeMatrixFeed(8).join("\n"));
