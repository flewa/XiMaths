const point = (angle: number, rayon: number) =>
  [100 + rayon * Math.sin(angle), 100 - rayon * Math.cos(angle)].map((value) => Math.round(value * 100) / 100);

/** Le temps d'une épreuve sur un cadran d'une heure : les minutes à prendre sont à la craie du
 * chapitre. Le texte à côté donne la durée, les lecteurs d'écran ignorent le dessin. */
export function Cadran({ minutes, className = "" }: { minutes: number; className?: string }) {
  const fin = (minutes / 60) * 2 * Math.PI;
  const [x, y] = point(fin, 76);
  // Le nombre se pose dans la part que le secteur laisse libre.
  const [nx, ny] = minutes <= 40 ? point(fin / 2 + Math.PI, 42) : [100, 100];
  return (
    <svg aria-hidden="true" viewBox="0 0 200 200" className={`cadran ${className}`}>
      {minutes < 60 ? (
        <path className="secteur" d={`M100 100V24A76 76 0 ${minutes > 30 ? 1 : 0} 1 ${x} ${y}Z`} />
      ) : (
        <circle className="secteur" cx="100" cy="100" r="76" />
      )}
      {Array.from({ length: 60 }, (_, minute) => {
        const angle = (minute / 60) * 2 * Math.PI;
        const cinq = minute % 5 === 0;
        const [x1, y1] = point(angle, 94);
        const [x2, y2] = point(angle, cinq ? 85 : 90);
        return <line key={minute} x1={x1} y1={y1} x2={x2} y2={y2} strokeWidth={cinq ? 2 : 1.2} className={minute <= minutes ? "prise" : undefined} />;
      })}
      <line x1="100" y1="100" x2="100" y2="26" strokeWidth="2.4" strokeLinecap="round" className="prise" />
      <circle cx="100" cy="100" r="3.6" className="pivot" />
      <text x={nx} y={ny} dy="0.34em" textAnchor="middle" className="font-titre">
        {minutes}
      </text>
    </svg>
  );
}
