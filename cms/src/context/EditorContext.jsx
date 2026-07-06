import { createContext, useContext, useState, useEffect } from "react";

const EditorContext = createContext();

export function EditorProvider({ children, initialData }) {

    const [content, setContent] = useState({});

    useEffect(() => {

        if (initialData) {

            setContent(initialData);

        }

    }, [initialData]);

    return (

        <EditorContext.Provider
            value={{
                content,
                setContent
            }}
        >

            {children}

        </EditorContext.Provider>

    );

}

export function useEditorContext() {

    return useContext(EditorContext);

}