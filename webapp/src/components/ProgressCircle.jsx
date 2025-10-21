import React from "react";
import "../styles/ProgressCircle.css";

const ProgressCircle = ({ percentage = 0, size = 50, strokeWidth = 4 }) => {
  const radius = 16;
  const circumference = 2 * Math.PI * radius;
  const offset = circumference - (percentage / 100) * circumference;

  return (
    <div className="chart" style={{ width: size, height: size }}>
      <svg width={size} height={size} viewBox="0 0 36 36">
        {/* Nền vòng tròn */}
        <path
          className="circle-bg"
          d="M18 2a16 16 0 1 1-0.001 0"
          fill="none"
          strokeWidth={strokeWidth}
        />
        {/* Vòng tiến độ */}
        <path
          className="circle-progress"
          d="M18 2a16 16 0 1 1-0.001 0"
          fill="none"
          strokeWidth={strokeWidth}
          strokeDasharray={circumference}
          strokeDashoffset={offset}
          transform="rotate(-90 18 18)"
        />
        {/* Số phần trăm */}
        <text
          x="50%"
          y="50%"
          dominantBaseline="middle"
          textAnchor="middle"
          className="circle-text"
        >
          {percentage}%
        </text>
      </svg>
    </div>
  );
};

export default ProgressCircle;