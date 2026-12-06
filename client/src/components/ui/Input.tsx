import type { InputHTMLAttributes } from "react";

interface InputProps extends InputHTMLAttributes<HTMLInputElement> {
  label?: string;
}

const Input = ({ label, className = "", ...props }: InputProps) => {
  return (
    <div>
      {label && (
        <label className="block text-xs tracking-widest text-gray-500 mb-3">
          {label}
        </label>
      )}
      <input
        className={`w-full bg-transparent border-b border-gray-300 pb-3 outline-none text-sm placeholder:text-gray-400 focus:border-violet-500 transition ${className}`}
        {...props}
      />
    </div>
  );
};

export default Input;
