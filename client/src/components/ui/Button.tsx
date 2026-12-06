import { ArrowRight } from "lucide-react";

interface ButtonProps {
  title: React.ReactNode;
  className?: string;
  href?: string;
  onClick?: () => void;
}

const Button = ({
  title,
  className = "",
  href,
  onClick,
}: ButtonProps) => {
  if (href) {
    return (
      <a
        className={`inline-flex items-center justify-between gap-2 rounded-full border border-black cursor-pointer ${className}`}
        href={href}
        onClick={onClick}
      >
        <span>{title}</span>
        <ArrowRight size={18} />
      </a>
    );
  }

  return (
    <button
      type="button"
      className={`inline-flex items-center justify-between gap-2 rounded-full border border-black cursor-pointer ${className}`}
      onClick={onClick}
    >
      <span>{title}</span>
      <ArrowRight size={18} />
    </button>
  );
};

export default Button;
