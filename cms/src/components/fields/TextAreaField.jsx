export default function TextAreaField({

    field,

    value,

    onChange

}) {

    return (

        <div
            style={{
                marginBottom: "20px"
            }}
        >

            <label
                style={{
                    display: "block",
                    marginBottom: "8px",
                    fontWeight: "600"
                }}
            >
                {field.label}
            </label>

            <textarea

                rows={5}

                value={value ?? ""}

                placeholder={field.placeholder || ""}

                onChange={(e) =>

                    onChange(e.target.value)

                }

                style={{

                    width: "100%",

                    padding: "12px",

                    border: "1px solid #d1d5db",

                    borderRadius: "8px",

                    resize: "vertical",

                    outline: "none",

                    fontSize: "15px",

                    boxSizing: "border-box"

                }}

            />

        </div>

    );

}