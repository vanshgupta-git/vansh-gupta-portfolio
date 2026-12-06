import Button from "../ui/Button";

const Navbar = () => {
  const resume = () => {
    window.location.href = "https://drive.google.com/file/d/1GFWxi6btyMEXcnGvyPeneTrK4seHi0u3/view?usp=sharing";
  };

  return (
    <header className="sticky top-2 z-50 w-full">
      <div className="w-full max-w-6xl mx-auto px-4 sm:px-6 lg:px-8">
        <nav className="flex justify-between items-center bg-white shadow-md py-3 px-4 sm:px-6 lg:px-8 rounded-full md:rounded-3xl">
          <div className="flex gap-2 sm:gap-3 items-center shrink-0">
            <img className="w-8 h-8 sm:w-10 sm:h-10 shrink-0" src="/logo.svg" alt="Logo" />
            <span className="text-base sm:text-xl text-gray-800 font-bold font-text truncate">
              Vansh Gupta
            </span>
          </div>

          <ul className="hidden lg:flex gap-7 font-text items-center text-gray-600 list-none">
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

          <div className="flex gap-2 items-center shrink-0">
            <Button
              title="Resume"
              className="text-black text-xs sm:text-sm px-3 sm:px-4 py-1.5 sm:py-2"
              onClick={resume}
            />
            <a
              href="#contact"
              className="bg-black rounded-full px-3 sm:px-4 py-1.5 sm:py-2 text-white border border-black cursor-pointer text-xs sm:text-sm font-medium hover:bg-gray-800 transition"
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
