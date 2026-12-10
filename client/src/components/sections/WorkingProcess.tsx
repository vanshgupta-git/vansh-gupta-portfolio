import SectionHeading from "../ui/SectionHeading";

const WorkingProcess = () => {
  const process = [
    {
      title: "Research",
      description:
        "Understanding the project, users, goals, and requirements before writing any code.",
    },
    {
      title: "Strategy",
      description:
        "Planning the structure, technologies, user experience, and development approach.",
    },
    {
      title: "Development",
      description:
        "Turning the plan into a functional, responsive, and polished digital product.",
    },
  ];

  return (
    <div className="w-full max-w-6xl 2xl:max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-14 sm:py-16 md:py-20 text-white">
      <div className="flex justify-center text-center mb-10 sm:mb-14 md:mb-20">
        <SectionHeading>
          MY WORKING PROCESS
        </SectionHeading>
      </div>

      <div className="max-w-4xl mx-auto">
        {process.map((item, index) => (
          <div
            key={item.title}
            className="grid grid-cols-[minmax(96px,1fr)_28px_2fr] sm:grid-cols-[1fr_48px_2fr] md:grid-cols-[1fr_60px_2fr] items-center min-h-[100px] sm:min-h-[130px]"
          >
            <div>
              <h3
                className={`font-text text-sm sm:text-xl md:text-2xl font-semibold ${
                  index === 0 ? "text-sky-400" : "text-white"
                }`}
              >
                {item.title}
              </h3>
            </div>

            <div className="relative self-stretch h-full flex items-center justify-center">
              {index !== process.length - 1 && (
                <div className="absolute top-1/2 bottom-0 w-px bg-white/40" />
              )}
              <div className="relative z-10 w-2 h-2 rounded-full bg-white" />
            </div>

            <div className="pl-3 sm:pl-6 md:pl-10 py-3">
              <p className="font-text text-xs sm:text-sm md:text-base leading-relaxed text-white/70 max-w-xl">
                {item.description}
              </p>
            </div>
          </div>
        ))}
      </div>
    </div>
  );
};

export default WorkingProcess;
