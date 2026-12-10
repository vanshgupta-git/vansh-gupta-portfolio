import SectionHeading from "../ui/SectionHeading";
import MarqueeStrip from "../ui/MarqueeStrip";
import { ExternalLink } from "lucide-react";

const DSA = () => {
  const profileUrl = "https://codolio.com/profile/vanshgupta_co";

  return (
    <>
      <div className="w-full max-w-6xl 2xl:max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 pt-14 sm:pt-16 md:pt-20 pb-28 sm:pb-32 md:pb-36">
        <SectionHeading>
          DSA
        </SectionHeading>

        <div>
          <p className="text-sm sm:text-base md:text-lg lg:text-xl text-gray-800 leading-relaxed mt-4 sm:mt-6 max-w-4xl">
            Problem-solving is an important part of my development journey.
            I regularly practice Data Structures and Algorithms to improve
            my logical thinking, coding efficiency, and problem-solving skills.
          </p>

          <div className="mt-8 sm:mt-10 overflow-hidden rounded-2xl border border-violet-500/30 shadow-lg">
            <iframe
              src={profileUrl}
              title="Vansh Gupta - Codolio Profile"
              className="w-full h-[460px] sm:h-[680px] md:h-[850px] lg:h-[950px] border-0 bg-white"
              loading="lazy"
              referrerPolicy="strict-origin-when-cross-origin"
            />
          </div>

          <div className="flex justify-center mt-8">
            <a
              href={profileUrl}
              target="_blank"
              rel="noopener noreferrer"
              className="flex items-center gap-2 px-5 sm:px-6 py-2.5 sm:py-3 rounded-xl border border-violet-500 text-violet-600 hover:bg-violet-500 hover:text-white transition-all duration-300 text-sm sm:text-base font-medium"
            >
              <span>View Codolio Profile</span>
              <ExternalLink size={18} />
            </a>
          </div>
        </div>
      </div>

      <div className="absolute bottom-0 left-1/2 z-20 w-[115%] -translate-x-1/2 translate-y-1/2">
        <MarqueeStrip />
      </div>
    </>
  );
};

export default DSA;
