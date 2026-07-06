import registry from "./FieldRegistry";

export default function FieldRenderer({
    field,
    value,
    onChange
}) {

    const Component = registry[field.type];

    if (!Component) {

        return (
            <div
                style={{
                    padding: "12px",
                    background: "#fff3cd",
                    border: "1px solid #ffeeba",
                    borderRadius: "6px",
                    marginBottom: "16px"
                }}
            >
                <strong>
                    Unsupported field type:
                </strong>{" "}
                {field.type}
            </div>
        );

    }

    return (
        <Component
            field={field}
            value={value}
            onChange={onChange}
        />
    );

}