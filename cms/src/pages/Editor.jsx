import useEditor from "../hooks/useEditor";

import DynamicForm from "../components/form/DynamicForm";

import { EditorProvider } from "../context/EditorContext";

export default function Editor() {

    const {

        page,

        loading

    } = useEditor("home");

    if (loading) {

        return <h2>Loading...</h2>;

    }

    return (

        <EditorProvider
            initialData={page.content}
        >

            <div
                style={{
                    width: "80%",
                    margin: "40px auto"
                }}
            >

                <h1>

                    {page.page.display_name}

                </h1>

                <DynamicForm

                    pageKey={page.page.page_key}

                    schema={page.schema}

                />

            </div>

        </EditorProvider>

    );

}