import Button from "../ui/Button";
import Input from "../ui/Input";
import SectionHeading from "../ui/SectionHeading";
import { ArrowUpRight } from "lucide-react";

const Contact = () => {
  return (
    <div className="w-full max-w-6xl 2xl:max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 pt-24 sm:pt-28 pb-16 sm:pb-24">
      <SectionHeading>
        Contact
      </SectionHeading>

      <div className="mt-4 sm:mt-6">
        <h3 className="text-xl sm:text-3xl md:text-4xl font-bold text-gray-900">
          Let's build something intelligent.
        </h3>

        <p className="text-sm sm:text-base md:text-lg lg:text-xl text-gray-700 mt-3 max-w-2xl leading-relaxed">
          Have an AI project, internship opportunity, research idea,
          software product, or ambitious engineering challenge?
          Let's talk.
        </p>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 gap-10 md:gap-12 lg:gap-16 mt-8 md:mt-12">
        <div className="flex flex-col min-w-0">
          <div className="border-t border-gray-300 py-4 sm:py-5">
            <h4 className="text-xs tracking-widest text-gray-500 mb-2 uppercase">
              Email
            </h4>
            <p className="text-sm sm:text-base md:text-lg text-gray-900 break-all">
              vansh51534@gmail.com
            </p>
          </div>

          <div className="border-t border-gray-300 py-4 sm:py-5">
            <h4 className="text-xs tracking-widest text-gray-500 mb-2 uppercase">
              Phone
            </h4>
            <p className="text-sm sm:text-base md:text-lg text-gray-900">
              +91 90122 61248
            </p>
          </div>

          <div className="border-t border-gray-300 py-4 sm:py-5">
            <h4 className="text-xs tracking-widest text-gray-500 mb-2 uppercase">
              Availability
            </h4>
            <p className="text-sm text-gray-600 max-w-md leading-relaxed">
              Open to internships, Web Development opportunities, research,
              and technical collaborations.
            </p>
          </div>

          <div className="border-t border-gray-300 py-4 sm:py-5">
            <h4 className="text-xs tracking-widest text-gray-500 mb-3 uppercase">
              Social
            </h4>

            <div className="flex flex-col gap-3 text-sm">
              <a
                href="https://github.com/vanshgupta-git"
                target="_blank"
                rel="noreferrer"
                className="flex items-center gap-1 hover:text-violet-500 transition w-fit"
              >
                <span>GitHub</span>
                <ArrowUpRight size={14} />
              </a>
              <a
                href="https://www.linkedin.com/in/vanshgupta-in/"
                target="_blank"
                rel="noreferrer"
                className="flex items-center gap-1 hover:text-violet-500 transition w-fit"
              >
                <span>LinkedIn</span>
                <ArrowUpRight size={14} />
              </a>
              <a
                href="https://x.com/vanshgupta_x"
                target="_blank"
                rel="noreferrer"
                className="flex items-center gap-1 hover:text-violet-500 transition w-fit"
              >
                <span>X</span>
                <ArrowUpRight size={14} />
              </a>
              <a
                href="https://leetcode.com/u/vanshgupta_lc/"
                target="_blank"
                rel="noreferrer"
                className="flex items-center gap-1 hover:text-violet-500 transition w-fit"
              >
                <span>LeetCode</span>
                <ArrowUpRight size={14} />
              </a>
            </div>
          </div>
        </div>

        <div>
          <form className="flex flex-col gap-6 sm:gap-7">
            <Input label="NAME" type="text" placeholder="Your full name" />
            <Input label="EMAIL" type="email" placeholder="you@company.com" />
            <Input label="SUBJECT" type="text" placeholder="What's this about?" />

            <div>
              <label className="block text-xs tracking-widest text-gray-500 mb-3 uppercase">
                Message
              </label>
              <textarea
                rows={4}
                placeholder="Tell me about the project or opportunity."
                className="w-full bg-transparent border-b border-gray-300 pb-3 outline-none resize-none text-sm placeholder:text-gray-400 focus:border-violet-500 transition"
              />
            </div>

            <div className="pt-2">
              <Button
                title="Send Message"
                className="bg-black hover:bg-gray-800 px-5 py-3 text-sm sm:text-base text-white transition w-fit"
              />
            </div>
          </form>
        </div>
      </div>
    </div>
  );
};

export default Contact;
