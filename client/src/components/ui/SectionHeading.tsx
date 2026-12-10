const SectionHeading = ({
  children,
  className = "",
}: {
  children: React.ReactNode;
  className?: string;
}) => {
  return (
    <div>
      <h2
        className={`font-hero text-[clamp(1.75rem,5.5vw+0.5rem,4.5rem)] leading-[1.1] break-words ${className}`}
      >
        {children}
      </h2>
    </div>
  );
};

export default SectionHeading;
