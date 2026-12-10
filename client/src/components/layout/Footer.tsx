import { ArrowUpRight } from "lucide-react";

const Footer = () => {
  return (
    <footer className="bg-[#101722] text-white pt-12 sm:pt-16 pb-8 overflow-hidden">
      <div className="w-full max-w-6xl 2xl:max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="mb-10 sm:mb-16">
          <p className="text-[10px] tracking-widest text-gray-400 mb-3 sm:mb-4">
            HAVE AN AMBITIOUS IDEA?
          </p>

          <h2 className="text-3xl sm:text-4xl md:text-5xl tracking-tight mb-5">
            Let's <span className="text-gray-500">build it.</span>
          </h2>

          <a
            href="#contact"
            className="inline-block bg-white hover:bg-gray-300 text-black text-xs font-medium px-5 py-2.5 rounded-full transition-all duration-300"
          >
            Contact Me
          </a>
        </div>

        <div className="border-t border-gray-700"></div>

        <div className="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-3 gap-8 py-8">
          <div>
            <div className="flex items-center gap-3 mb-4">
              <span className="text-2xl font-light">
                <img className="w-10 h-10" src="/logo.svg" alt="Logo" />
              </span>
              <span className="text-sm font-medium">Vansh Gupta</span>
            </div>

            <p className="text-xs text-gray-400 leading-relaxed">
              Full Stack Development · Web Developer · Problem Solver
            </p>
          </div>

          <div>
            <h3 className="text-[10px] tracking-widest text-gray-400 mb-4 uppercase">
              Navigate
            </h3>

            <div className="flex flex-col gap-2 text-xs text-gray-300">
              {[
                ["Home", "#home"],
                ["About", "#about"],
                ["Skills", "#skills"],
                ["Projects", "#projects"],
                ["DSA", "#dsa"],
                ["Contact", "#contact"],
              ].map(([name, link]) => (
                <a
                  key={name}
                  href={link}
                  className="w-fit hover:text-orange-400 transition-colors"
                >
                  {name}
                </a>
              ))}
            </div>
          </div>

          <div>
            <h3 className="text-[10px] tracking-widest text-gray-400 mb-4 uppercase">
              Elsewhere
            </h3>

            <div className="flex flex-col gap-2 text-xs text-gray-300">
              {[
                ["GitHub", "https://github.com/vanshgupta-git"],
                ["LinkedIn", "https://linkedin.com/in/vanshgupta-in"],
                ["X", "https://x.com/vanshgupta_x"],
                ["LeetCode", "https://leetcode.com/vanshgupta_lc"],
                ["Email", "mailto:vansh51534@gmail.com"],
              ].map(([name, link]) => (
                <a
                  key={name}
                  href={link}
                  target={link.startsWith("mailto:") ? undefined : "_blank"}
                  rel="noreferrer"
                  className="flex items-center gap-1 w-fit hover:text-orange-400 transition-colors"
                >
                  {name}
                  <ArrowUpRight size={11} />
                </a>
              ))}
            </div>
          </div>
        </div>

        <div className="flex flex-col items-center justify-center py-6 sm:py-8 select-none overflow-hidden">
          <span
            className="text-[clamp(3.25rem,16vw,13rem)] leading-[0.85] font-bold tracking-tight text-transparent text-center"
            style={{ WebkitTextStroke: "1px #343B46" }}
          >
            VANSH
          </span>

          <span
            className="text-[clamp(3.25rem,16vw,13rem)] leading-[0.85] font-bold tracking-tight text-transparent text-center"
            style={{ WebkitTextStroke: "1px #343B46" }}
          >
            GUPTA
          </span>
        </div>

        <div className="border-t border-gray-700 mt-4 sm:mt-6 pt-5 flex flex-col sm:flex-row justify-between items-center gap-3 text-[10px] text-gray-400 text-center sm:text-left">
          <p>© 2026 Vansh Gupta. All rights reserved.</p>
          <p>Designed & engineered with care.</p>
        </div>
      </div>
    </footer>
  );
};

export default Footer;
