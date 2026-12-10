import Button from "../ui/Button";

const Navbar = () => {
  const resume = () => {
    window.location.href = "https://drive.google.com/file/d/1GFWxi6btyMEXcnGvyPeneTrK4seHi0u3/view?usp=sharing";
  };

  return (
    <header className="sticky top-2 z-50 w-full">
      <div className="w-full max-w-6xl 2xl:max-w-7xl mx-auto px-2.5 sm:px-6 lg:px-8">
        <nav className="flex justify-between items-center gap-2 bg-white outline shadow-md py-2.5 sm:py-3 px-3 sm:px-6 lg:px-8 rounded-full md:rounded-3xl">
          <div className="flex gap-1.5 sm:gap-3 items-center min-w-0">
            <img
              className="w-7 h-7 sm:w-9 sm:h-9 md:w-10 md:h-10 shrink-0"
              src="/logo.svg"
              alt="Logo"
            />
            <span className="text-xs sm:text-base md:text-xl text-gray-800 font-bold font-text truncate">
              Vansh Gupta
            </span>
          </div>

          <ul className="hidden md:flex gap-4 lg:gap-7 font-text text-sm lg:text-base items-center text-gray-600 list-none">
            <li>
              <a href="#home" className="hover:text-black transition">Home</a>
            </li>
            <li>
              <a href="#about" className="hover:text-black transition">About</a>
            </li>
            <li>
              <a href="#projects" className="hover:text-black transition">Projects</a>
            </li>
            <li>
              <a href="#skills" className="hover:text-black transition">Skills</a>
            </li>
            <li>
              <a href="#dsa" className="hover:text-black transition">DSA</a>
            </li>
          </ul>

          <div className="flex gap-1.5 sm:gap-2 items-center shrink-0">
            <Button
              title="Resume"
              className="text-black text-[11px] sm:text-xs lg:text-sm px-2.5 sm:px-3.5 lg:px-4 py-1.5 sm:py-2"
              onClick={resume}
            />
            <a
              href="#contact"
              className="bg-black rounded-full px-2.5 sm:px-3.5 lg:px-4 py-1.5 sm:py-2 text-white border border-black cursor-pointer text-[11px] sm:text-xs lg:text-sm font-medium hover:bg-gray-800 transition whitespace-nowrap"
            >
              Contact Me
            </a>
          </div>
        </nav>
      </div>
    </header>
  );
};

export default Navbar;
