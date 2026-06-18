<?xml version="1.0" encoding="utf-8"?>
<Element>
    <PropertyPalette>
        <Tab TextId="1" Text="Tab name">
            <Expander Text="Attribute to copy">
                <Node ID="qssrdfrwsuqptbtvyuxbbvsavqxdwfaw" />
                <Node ID="ayswbyrctafvteyaaeybasdsfxryvetd" />
            </Expander>
            <Expander Text="Object selection">
                <Node ID="yrpetttbyvrutqtpxxxacucvadabrped" />
                <Node ID="tqpvbvuwpbasttytxfffxetdtqwypwyf" />
            </Expander>
        </Tab>
    </PropertyPalette>
    <Script>
        <Name>NodeScript.py</Name>
        <Title>NodeScript</Title>
        <Version>2.0.0</Version>
        <VSPlacementPointInput>False</VSPlacementPointInput>
        <VSMultiPlacement>False</VSMultiPlacement>
        <Interactor>True</Interactor>
        <ReadLastInput>True</ReadLastInput>
        <SubElements>Transfer attribute.pyp</SubElements>
    </Script>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Modernized Library\Allplan Common\Palette Controls\NodeIntegerInput.pypsub</PyP>
        <Uuid>f0c44120-9991-4455-8159-81a856296956</Uuid>
        <Name>Integer Input</Name>
        <Enabled>True</Enabled>
        <ID>qssrdfrwsuqptbtvyuxbbvsavqxdwfaw</ID>
        <DefaultValues>
            <DefaultValue Name="Value" Text="Attribute number">507</DefaultValue>
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\ModelObjects\Selection\NodeSelectObjectsByAreaInput.pypsub</PyP>
        <Uuid>ddpvextxcuyptyvvxapaavcyrvtatdbu</Uuid>
        <Name>SelectObjectsByAreaInput</Name>
        <Enabled>True</Enabled>
        <ID>yrpetttbyvrutqtpxxxacucvadabrped</ID>
        <DefaultValues>
            <DefaultValue Name="DisplayText" Text="Select object with the desired attribute" />
            <DefaultValue Name="Reset" Text="Change first object" />
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Script\NodeExecPythonScript.pypsub</PyP>
        <Uuid>222C1220-BF36-4B7D-AAF9-A9FFF1C3B73A</Uuid>
        <Name>ExecPythonScript</Name>
        <Enabled>True</Enabled>
        <ID>rswvbvrtvrsrtcfbbrebuyrpufyvtxpe</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Script">import NemAll_Python_IFW_ElementAdapter as AllplanElementAdapter
import NemAll_Python_BaseElements as AllplanBaseElements

def function_to_execute(first_object, attribute_number):    
    attributes = AllplanBaseElements.ElementsAttributeService.GetAttributes(first_object, AllplanBaseElements.eAttibuteReadState.ReadAllAndComputable)
    object_name = "Unamed"
    for attribute in attributes:
        if attribute[0] == attribute_number:
            object_name = attribute[1]
            break
    return object_name</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Parameter">
                <Link NodeId="yrpetttbyvrutqtpxxxacucvadabrped" Name="SelectedObjects" />
                <Link NodeId="qssrdfrwsuqptbtvyuxbbvsavqxdwfaw" Name="Value" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\General\NodeConvertDataType.pypsub</PyP>
        <Uuid>B543081A-75F8-4497-8571-075BD0792208</Uuid>
        <Name>ConvertDataType</Name>
        <Enabled>True</Enabled>
        <ID>cbdxwybepbrfttfeywbuatpeyepwcqqp</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="TargetType">1247</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Source">
                <Link NodeId="rswvbvrtvrsrtcfbbrebuyrpufyvtxpe" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\General\NodeShowInPalette.pypsub</PyP>
        <Uuid>wsusctbsrtfutwatbqefersswqfrrwqy</Uuid>
        <Name>ShowInPalette</Name>
        <Enabled>True</Enabled>
        <ID>ayswbyrctafvteyaaeybasdsfxryvetd</ID>
        <DefaultValues>
            <DefaultValue Name="ValueInPalette" Text="Attribute value" />
        </DefaultValues>
        <Constraints>
            <Constraint Name="Value">
                <Link NodeId="cbdxwybepbrfttfeywbuatpeyepwcqqp" Name="Output" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Script\NodeExecPythonScript.pypsub</PyP>
        <Uuid>222C1220-BF36-4B7D-AAF9-A9FFF1C3B73A</Uuid>
        <Name>ExecPythonScript</Name>
        <Enabled>True</Enabled>
        <ID>dacuffvwddfbtraqyawuybfaapepfpas</ID>
        <DefaultValues>
            <DefaultValue Name="Script">def function_to_execute(input):    # add the parameter here
    """ implement the script code here """

    return []
                </DefaultValue>
            <DefaultValue Name="CreateModelPreviewObjects">True</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Parameter">
                <Link NodeId="ayswbyrctafvteyaaeybasdsfxryvetd" Name="ValueInPalette" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\ModelObjects\Selection\NodeSelectObjectsByAreaInput.pypsub</PyP>
        <Uuid>ddpvextxcuyptyvvxapaavcyrvtatdbu</Uuid>
        <Name>SelectObjectsByAreaInput</Name>
        <Enabled>True</Enabled>
        <ID>tqpvbvuwpbasttytxfffxetdtqwypwyf</ID>
        <DefaultValues>
            <DefaultValue Name="DisplayText" Text="Select the object to copy the attribute to" />
        </DefaultValues>
        <Constraints>
            <Constraint Name="ObjectFilter">
                <Link NodeId="dacuffvwddfbtraqyawuybfaapepfpas" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Script\NodeExecPythonScript.pypsub</PyP>
        <Uuid>222C1220-BF36-4B7D-AAF9-A9FFF1C3B73A</Uuid>
        <Name>ExecPythonScript</Name>
        <Enabled>True</Enabled>
        <ID>pttsfawtrfcytcrcbqqcpawyspeysbwp</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Script">import NemAll_Python_IFW_ElementAdapter as AllplanElementAdapter
import NemAll_Python_BaseElements as AllplanBaseElements

def function_to_execute(first_object, second_object, attribute_number):    
    
    attributes = AllplanBaseElements.ElementsAttributeService.GetAttributes(first_object, AllplanBaseElements.eAttibuteReadState.ReadAllAndComputable)
    object_name = "Unamed"
    for attribute in attributes:
        if attribute[0] == attribute_number:
            object_name = attribute[1]
            break
            
    if object_name != "Unamed":
        
        element_list = AllplanElementAdapter.BaseElementAdapterList()
        element_list.append(second_object)
        attr_list = []
        attr_list.append((attribute_number, object_name))            
        AllplanBaseElements.ElementsAttributeService.ChangeAttributes(attr_list, element_list)
    

    return object_name</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Parameter">
                <Link NodeId="yrpetttbyvrutqtpxxxacucvadabrped" Name="SelectedObjects" />
                <Link NodeId="tqpvbvuwpbasttytxfffxetdtqwypwyf" Name="SelectedObjects" />
                <Link NodeId="qssrdfrwsuqptbtvyuxbbvsavqxdwfaw" Name="Value" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Workflow\NodeRestartScript.pypsub</PyP>
        <Uuid>vctycsppvctxtwyuabxwufwvydqxytws</Uuid>
        <Name>RestartScript</Name>
        <Enabled>True</Enabled>
        <ID>dacvaartewpqtpurxxuqsxexbrqwxxsa</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="NodeConnector">
                <Link NodeId="qssrdfrwsuqptbtvyuxbbvsavqxdwfaw" Name="Value" />
                <Link NodeId="pttsfawtrfcytcrcbqqcpawyspeysbwp" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
</Element>