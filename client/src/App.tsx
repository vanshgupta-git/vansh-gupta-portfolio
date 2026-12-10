import Navbar from "./components/layout/Navbar";
import Footer from "./components/layout/Footer";

import Hero from "./components/sections/Hero";
import About from "./components/sections/About";
import WorkingProcess from "./components/sections/WorkingProcess";
import Projects from "./components/sections/Projects";
import GithubStats from "./components/sections/GithubStats";
import Skills from "./components/sections/Skills";
import DSA from "./components/sections/DSA";
import Contact from "./components/sections/Contact";

const App = () => {
  return (
    <div className="min-h-screen bg-white text-gray-900 overflow-x-clip">
      <Navbar />

      <main className="overflow-x-clip">
        <section id="home" className="relative z-20 min-h-[calc(100svh-4.5rem)] md:min-h-screen flex flex-col justify-center">
          <Hero />
        </section>

        <section
          id="about"
          className="md:min-h-screen bg-sky-100 bg-[radial-gradient(circle,#cbd5e1_1.3px,transparent_1px)] bg-[size:40px_40px]"
        >
          <About />
        </section>

        <section id="working-process" className="md:min-h-screen bg-[#0b0b0b]">
          <WorkingProcess />
        </section>

        <section id="projects" className="md:min-h-screen bg-white">
          <Projects />
        </section>

        <section id="github-stats" className="md:min-h-screen bg-black">
          <GithubStats />
        </section>

        <section id="skills" className="md:min-h-screen bg-white">
          <Skills />
        </section>

        <section id="dsa" className="relative z-20 md:min-h-screen bg-white flex flex-col justify-center">
          <DSA />
        </section>

        <section id="contact" className="md:min-h-screen bg-white">
          <Contact />
        </section>
      </main>

      <Footer />
    </div>
  );
};

export default App;
