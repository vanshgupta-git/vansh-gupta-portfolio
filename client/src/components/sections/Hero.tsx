import SectionHeading from "../ui/SectionHeading";
import Button from "../ui/Button";
import MarqueeStrip from "../ui/MarqueeStrip";

const Hero = () => {
  return (
    <>
      <div className="w-full max-w-6xl 2xl:max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 pt-8 pb-24 sm:pt-12 sm:pb-28 md:py-24 lg:py-28 flex-1 flex items-center">
        <div className="w-full flex flex-col-reverse md:flex-row justify-between items-center gap-8 md:gap-10 lg:gap-14">
          <div className="flex flex-col justify-around gap-5 sm:gap-7 md:gap-8 lg:gap-10 text-center md:text-left items-center md:items-start max-w-xl">
            <SectionHeading>
              CREATIVE WEB -DEVELOPER
            </SectionHeading>

            <p className="font-text text-sm sm:text-base lg:text-lg text-gray-700 leading-relaxed max-w-lg">
              Third-year CSE student turning code into real products — full-stack builds with React and Node, sharpened by a steady grind on DSA.
            </p>

            <Button
              title="About Me"
              href="#about"
              className="bg-black hover:bg-gray-800 px-5 py-2.5 sm:py-3 text-sm sm:text-base lg:text-lg text-white transition w-fit"
            />
          </div>

          <div className="relative w-[min(68vw,15rem)] sm:w-68 md:w-76 lg:w-92 xl:w-96 aspect-square group shrink-0">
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
