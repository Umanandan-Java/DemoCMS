export default function TextField({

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
                    fontWeight: "600",
                    fontSize: "14px",
                    color: "#374151"
                }}
            >
                {field.label}

                {field.required && (
                    <span
                        style={{
                            color: "red",
                            marginLeft: "4px"
                        }}
                    >
                        *
                    </span>
                )}

            </label>

            <input

                type="text"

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

                    outline: "none",

                    fontSize: "15px",

                    boxSizing: "border-box"

                }}

            />

            {field.helpText && (

                <small
                    style={{
                        display: "block",
                        marginTop: "6px",
                        color: "#6b7280"
                    }}
                >
                    {field.helpText}
                </small>

            )}

        </div>

    );

}