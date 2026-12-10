import SectionHeading from "../ui/SectionHeading";

const About = () => {
  return (
    <div className="w-full max-w-6xl 2xl:max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 pt-24 sm:pt-28 pb-16 sm:pb-24">
      <SectionHeading>
        ABOUT
      </SectionHeading>

      <div>
        <p className="text-sm sm:text-base md:text-lg lg:text-xl text-gray-800 leading-relaxed mt-4 sm:mt-6 max-w-4xl">
          I'm a third-year Computer Science undergraduate at RKGIT, Ghaziabad, and a full-stack web developer currently interning with the IT & Digital Operations team at Gift a Smile Foundation (NIVA). My focus is on building practical, user-friendly web applications — from internal admin tools to campus-safety products — using React and TypeScript.
        </p>

        <div className="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-3 gap-8 mt-8 sm:mt-10 md:mt-12">
          <div className="flex flex-col gap-3">
            <h3 className="text-base sm:text-lg md:text-xl font-extrabold text-gray-900">Strategy</h3>
            <ul className="list-disc list-inside flex flex-col text-sm sm:text-base gap-2 text-gray-700">
              <li>Full-Stack Product Thinking</li>
              <li>UI/UX-Focused Development</li>
              <li>Internal Tooling & Automation</li>
            </ul>
          </div>

          <div className="flex flex-col gap-3">
            <h3 className="text-base sm:text-lg md:text-xl font-extrabold text-gray-900">My Skills</h3>
            <ul className="list-disc list-inside flex flex-col text-sm sm:text-base gap-2 text-gray-700">
              <li>React</li>
              <li>TypeScript</li>
              <li>Node.js</li>
              <li>MongoDB / MySQL</li>
            </ul>
          </div>

          <div className="flex flex-col gap-3">
            <h3 className="text-base sm:text-lg md:text-xl font-extrabold text-gray-900">Advice</h3>
            <ul className="list-disc list-inside flex flex-col text-sm sm:text-base gap-2 text-gray-700">
              <li>Iterative Development</li>
              <li>Clean Component Architecture</li>
              <li>User-Centered Design</li>
            </ul>
          </div>
        </div>
      </div>
    </div>
  );
};

export default About;
