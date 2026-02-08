export default function ToothMap({ findings }) {
  // Cria array de 32 dentes (1-32)
  const teeth = Array.from({ length: 32 }, (_, i) => ({
    number: i + 1,
    finding: findings?.[i + 1] || "Normal",
  }));

  return (
    <div
      style={{
        display: "grid",
        gridTemplateColumns: "repeat(8, 1fr)",
        gap: "5px",
      }}
    >
      {teeth.map((tooth) => (
        <div
          key={tooth.number}
          style={{
            border: "1px solid #ccc",
            padding: "5px",
            backgroundColor: tooth.finding !== "Normal" ? "#ffdddd" : "#ddffdd",
          }}
        >
          <strong>{tooth.number}</strong>: {tooth.finding}
        </div>
      ))}
    </div>
  );
}
