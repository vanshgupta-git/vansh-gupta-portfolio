const SectionHeading = ({
  children,
  className = "",
}: {
  children: React.ReactNode;
  className?: string;
}) => {
  return (
    <div>
      <h2 className={`font-hero text-3xl sm:text-5xl md:text-6xl lg:text-7xl leading-tight ${className}`}>
        {children}
      </h2>
    </div>
  );
};

export default SectionHeading;
