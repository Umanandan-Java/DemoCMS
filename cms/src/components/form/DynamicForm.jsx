import SectionRenderer from "./SectionRenderer";

import { useEditorContext } from "../../context/EditorContext";

import { saveDraft } from "../../api/cmsApi";

export default function DynamicForm({

    schema,

    pageKey

}){

    const {

        content

    } = useEditorContext();

    async function handleSave(){

        try{

            await saveDraft(

                pageKey,

                content

            );

            alert("Draft Saved Successfully");

        }

        catch(error){

            console.error(error);

            alert("Failed");

        }

    }

    return(

        <>

            {

                schema.sections.map(section=>(

                    <SectionRenderer

                        key={section.key}

                        section={section}

                    />

                ))

            }

            <button

                onClick={handleSave}

                style={{

                    marginTop:30,

                    padding:"12px 25px"

                }}

            >

                Save Draft

            </button>

        </>

    )

}