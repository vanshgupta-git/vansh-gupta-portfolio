import SectionHeading from "../ui/SectionHeading";
import Button from "../ui/Button";
import MarqueeStrip from "../ui/MarqueeStrip";

const Hero = () => {
  return (
    <>
      <div className="w-full max-w-6xl mx-auto px-4 sm:px-6 lg:px-8 py-10 md:py-16 flex-1 flex items-center">
        <div className="w-full flex flex-col-reverse md:flex-row justify-between items-center gap-8 md:gap-12">
          <div className="flex flex-col justify-around gap-6 sm:gap-8 md:gap-10 text-center md:text-left items-center md:items-start max-w-xl">
            <SectionHeading>
              CREATIVE WEB -DEVELOPER
            </SectionHeading>

            <p className="font-text text-base sm:text-lg text-gray-700 leading-relaxed">
              Third-year CSE student turning code into real products — full-stack builds with React and Node, sharpened by a steady grind on DSA.
            </p>

            <Button
              title="About Me"
              href="#about"
              className="bg-black hover:bg-gray-800 px-5 py-3 text-base sm:text-lg text-white transition w-fit"
            />
          </div>

          <div className="relative w-56 h-56 sm:w-72 sm:h-72 md:w-80 md:h-80 lg:w-96 lg:h-96 group shrink-0">
            <img
              className="w-full h-full object-cover rounded-3xl group-hover:scale-105 transition-all duration-300"
              src="/me.png"
              alt="Vansh Gupta"
            />
          </div>
        </div>
      </div>

      <div className="absolute bottom-0 left-1/2 z-20 w-[115%] -translate-x-1/2 translate-y-1/2">
        <MarqueeStrip />
      </div>
    </>
  );
};

export default Hero;
