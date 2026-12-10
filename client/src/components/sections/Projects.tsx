import Card from "../ui/Card";
import SectionHeading from "../ui/SectionHeading";

const Projects = () => {
  return (
    <div className="w-full max-w-6xl 2xl:max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-14 sm:py-16 md:py-20">
      <SectionHeading>
        TAKE A LOOK AT MY RECENT PROJECT
      </SectionHeading>

      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6 mt-8 sm:mt-12">
        <Card
          title="Gift a Smile Foundation"
          description="Official website of NIVA Gift a Smile Foundation — a non-profit organization dedicated to bringing smiles to underserved communities."
          projectLink="https://giftasmilefoundation.org"
          projectImage="https://image.thum.io/get/width/1200/crop/675/https://giftasmilefoundation.org//?"
        />
        <Card
          title="NIVA"
          description="AI-powered campus health and emergency companion."
          projectLink="https://niva-care.vercel.app"
          projectImage="https://image.thum.io/get/width/1200/crop/675/https://niva-care.vercel.app/?"
        />
        <Card
          title="Netflix Clone"
          description="A Front-end Netflix Clone Project looks similar to Netflix."
          projectLink="https://netflix-clone-html-css.vercel.app"
          projectImage="https://image.thum.io/get/width/1200/crop/675/https://netflix-clone-html-css.vercel.app/?"
        />
      </div>
    </div>
  );
};

export default Projects;
