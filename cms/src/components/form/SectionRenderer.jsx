import FieldRenderer from "./FieldRenderer";

import { useEditorContext } from "../../context/EditorContext";

export default function SectionRenderer({

    section

}){

    const {

        content,

        setContent

    } = useEditorContext();

    const sectionData =

        content?.[section.key] || {};

    return(

        <div

            style={{

                border:"1px solid #ddd",

                padding:"25px",

                marginBottom:"25px"

            }}

        >

            <h2>

                {section.title}

            </h2>

            {

                section.fields.map(field=>(

                    <FieldRenderer

                        key={field.name}

                        field={field}

                        value={

                            sectionData[field.name]

                        }

                        onChange={(newValue)=>{

                            setContent({

                                ...content,

                                [section.key]:{

                                    ...sectionData,

                                    [field.name]:newValue

                                }

                            })

                        }}

                    />

                ))

            }

        </div>

    )

}