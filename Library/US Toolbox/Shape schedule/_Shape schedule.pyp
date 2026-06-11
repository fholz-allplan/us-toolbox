<?xml version="1.0" encoding="utf-8"?>
<Element>
    <PropertyPalette>
        <Tab TextId="1" Text="Tab name">
            <Expander Text="Insertion point">
                <Node ID="fxxeytdwwwbqtpdcxyabawffcvcpweet" />
            </Expander>
            <Expander Text="Grid settings">
                <Node ID="taycqdudwcettffwyeeyqtqubfuqtrux" />
                <Node ID="rbeafxvbawsxtceuadwxefwcefbqefea" />
                <Node ID="etxaqsexcucdtpcbbbpbxtxsqsqruvqc" />
            </Expander>
            <Expander Text="Schedule settings">
                <Node ID="ueqdsqaqfayrtuadasbryattbcwycfvy" />
                <Node ID="sbebatwceqsxtyaraetruurxqwtedcer" />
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
        <SubElements>Shape schedule.pyp</SubElements>
    </Script>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\PointsInput\NodePoint3DInput.pypsub</PyP>
        <Uuid>eewfedsqceqxtbxwxwtdeseaeaurbuyb</Uuid>
        <Name>Point3DInput</Name>
        <Enabled>True</Enabled>
        <ID>fxxeytdwwwbqtpdcxyabawffcvcpweet</ID>
        <DefaultValues>
            <DefaultValue Name="Point" Visible="false" />
            <DefaultValue Name="Point.X" Visible="false" />
            <DefaultValue Name="Point.Y" Visible="false" />
            <DefaultValue Name="Point.Z" Visible="false" />
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Modernized Library\Allplan Common\Palette Controls\NodeIntegerInput.pypsub</PyP>
        <Uuid>f0c44120-9991-4455-8159-81a856296956</Uuid>
        <Name>&gt;max colunns</Name>
        <Enabled>True</Enabled>
        <ID>taycqdudwcettffwyeeyqtqubfuqtrux</ID>
        <DefaultValues>
            <DefaultValue Name="Value" Text="Max columns">3</DefaultValue>
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Modernized Library\Allplan Common\Palette Controls\NodeLengthInput.pypsub</PyP>
        <Uuid>9369cfcc-e084-4a1b-a5b1-b30c1be89367</Uuid>
        <Name>&gt;column width</Name>
        <Enabled>True</Enabled>
        <ID>rbeafxvbawsxtceuadwxefwcefbqefea</ID>
        <DefaultValues>
            <DefaultValue Name="Length" Text="Column width">225.044</DefaultValue>
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Modernized Library\Allplan Common\Palette Controls\NodeLengthInput.pypsub</PyP>
        <Uuid>9369cfcc-e084-4a1b-a5b1-b30c1be89367</Uuid>
        <Name>&gt;row height</Name>
        <Enabled>True</Enabled>
        <ID>etxaqsexcucdtpcbbbpbxtxsqsqruvqc</ID>
        <DefaultValues>
            <DefaultValue Name="Length" Text="Row height">175.006</DefaultValue>
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\InputControls\NodeCheckboxInput.pypsub</PyP>
        <Uuid>wqpsqybfdwwdtrvrxfswyqfuuvwqrqvw</Uuid>
        <Name>&gt;ignore unidentified shape</Name>
        <Enabled>True</Enabled>
        <ID>ueqdsqaqfayrtuadasbryattbcwycfvy</ID>
        <DefaultValues>
            <DefaultValue Name="Checkbox" Text="Ignore unidentified shape">True</DefaultValue>
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Modernized Library\Allplan Common\Palette Controls\NodeStringInput.pypsub</PyP>
        <Uuid>a41ffbd7-e145-4b50-83d1-a10401cff123</Uuid>
        <Name>&gt;unidentified shape</Name>
        <Enabled>True</Enabled>
        <ID>sbebatwceqsxtyaraetruurxqwtedcer</ID>
        <DefaultValues>
            <DefaultValue Name="String" Text="Unidentified shape">99</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="IsEnabled">
                <Link NodeId="ueqdsqaqfayrtuadasbryattbcwycfvy" Name="Checkbox" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\ModelObjects\Selection\NodeSelectAllObjects.pypsub</PyP>
        <Uuid>ED145B90-469A-4E64-BCF5-479F5D130208</Uuid>
        <Name>SelectAllObjects</Name>
        <Enabled>True</Enabled>
        <ID>yxdcqvbucsbxttwpysabaqdcbxdaypfw</ID>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Script\NodeExecPythonScript.pypsub</PyP>
        <Uuid>222C1220-BF36-4B7D-AAF9-A9FFF1C3B73A</Uuid>
        <Name>#get shape codes</Name>
        <Enabled>True</Enabled>
        <ID>eyadxfcabupatcewxwtxdydvtryfsdcq</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Script">
import NemAll_Python_IFW_ElementAdapter as AllplanElementAdapter
import NemAll_Python_Reinforcement as AllplanReinf
import NemAll_Python_Utility as AllplanUtil

def function_to_execute(elements, ignore_unidentified, unidentified_shape): 
    print(len(elements))
    bar_shape_codes_list = list() 
    for element in elements:
        if element == AllplanElementAdapter.BarsDefinition_TypeUUID:
            code_count, bar_shape_codes, lengths = AllplanReinf.ReinforcementService.GetBarShapeCode(element, AllplanReinf.ReinforcementService.BarShapeCodeStandard.eACI)
            if len(bar_shape_codes) &gt; 0:
                bar_code = bar_shape_codes[0][0]
                if bar_code not in bar_shape_codes_list:
                    bar_shape_codes_list.append(bar_code)    
    
    if ignore_unidentified and unidentified_shape in bar_shape_codes_list:
        bar_shape_codes_list.remove(unidentified_shape)
        
    bar_shape_codes_list = sorted(bar_shape_codes_list, key=lambda x: (0, int(x)) if x.isdigit() else (1, x))    
    return bar_shape_codes_list
</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Parameter">
                <Link NodeId="yxdcqvbucsbxttwpysabaqdcbxdaypfw" Name="SelectedObjects" />
                <Link NodeId="ueqdsqaqfayrtuadasbryattbcwycfvy" Name="Checkbox" />
                <Link NodeId="sbebatwceqsxtyaraetruurxqwtedcer" Name="String" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Operators\NodeOperatorNegative.pypsub</PyP>
        <Uuid>udruqyedbbaetpfsapcccdwqauvptwbs</Uuid>
        <Name>OperatorNegative</Name>
        <Enabled>True</Enabled>
        <ID>dddeassauvbctveyyxudefsypepsfccu</ID>
        <Constraints>
            <Constraint Name="Value">
                <Link NodeId="etxaqsexcucdtpcbbbpbxtxsqsqruvqc" Name="Length" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\List\Access\NodeListLength.pypsub</PyP>
        <Uuid>syadurdfbtxrtvtbyfctqesvcsxfbawx</Uuid>
        <Name>ListLength</Name>
        <Enabled>True</Enabled>
        <ID>dvqfayuuaywutrsrxexsfttybdveavxc</ID>
        <Constraints>
            <Constraint Name="List">
                <Link NodeId="eyadxfcabupatcewxwtxdydvtryfsdcq" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Operators\NodeOperatorDivision.pypsub</PyP>
        <Uuid>xxqqxqquuvxbtrxpaapctdwrfbaqyrfq</Uuid>
        <Name>OperatorDivision</Name>
        <Enabled>True</Enabled>
        <ID>qtuwexcyeyastxquyutyuuvsbafxfpup</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Round">2</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Value">
                <Link NodeId="dvqfayuuaywutrsrxexsfttybdveavxc" Name="Length" />
            </Constraint>
            <Constraint Name="DivisionValue">
                <Link NodeId="taycqdudwcettffwyeeyqtqubfuqtrux" Name="Value" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Operators\NodeOperatorNegative.pypsub</PyP>
        <Uuid>udruqyedbbaetpfsapcccdwqauvptwbs</Uuid>
        <Name>OperatorNegative</Name>
        <Enabled>True</Enabled>
        <ID>uusvtuxpcutsteccxvqtarybyfawuyyy</ID>
        <Constraints>
            <Constraint Name="Value">
                <Link NodeId="rbeafxvbawsxtceuadwxefwcefbqefea" Name="Length" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Transformation\NodeMoveByVector.pypsub</PyP>
        <Uuid>qqfxubdwuyvwttaqyuuybdbwtawddxpd</Uuid>
        <Name>MoveByVector</Name>
        <Enabled>True</Enabled>
        <ID>uspwcaxcxwcettpcbxbuaydrdycectbx</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Distance">Vector3D(-225.044, 175.006, 0.0)</DefaultValue>
            <DefaultValue Name="CreateHandles">False</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="ObjectsToMove">
                <Link NodeId="fxxeytdwwwbqtpdcxyabawffcvcpweet" Name="Point" />
            </Constraint>
            <Constraint Name="Distance.X">
                <Link NodeId="uusvtuxpcutsteccxvqtarybyfawuyyy" Name="Result" />
            </Constraint>
            <Constraint Name="Distance.Y">
                <Link NodeId="etxaqsexcucdtpcbbbpbxtxsqsqruvqc" Name="Length" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Transformation\NodeMoveByVector.pypsub</PyP>
        <Uuid>qqfxubdwuyvwttaqyuuybdbwtawddxpd</Uuid>
        <Name>MoveByVector</Name>
        <Enabled>True</Enabled>
        <ID>avfsqaytwrubtvyqarswsuqudparvssw</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Distance">Vector3D(225.044, 0.0, 0.0)</DefaultValue>
            <DefaultValue Name="CreateHandles">False</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="RepeatCount">
                <Link NodeId="taycqdudwcettffwyeeyqtqubfuqtrux" Name="Value" />
            </Constraint>
            <Constraint Name="ObjectsToMove">
                <Link NodeId="uspwcaxcxwcettpcbxbuaydrdycectbx" Name="Objects" />
            </Constraint>
            <Constraint Name="Distance.X">
                <Link NodeId="rbeafxvbawsxtceuadwxefwcefbqefea" Name="Length" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Transformation\NodeMoveByVector.pypsub</PyP>
        <Uuid>qqfxubdwuyvwttaqyuuybdbwtawddxpd</Uuid>
        <Name>MoveByVector</Name>
        <Enabled>True</Enabled>
        <ID>pscrxeexadcutrtvbqqrysfarbrxwwws</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Distance">Vector3D(0.0, -175.006, 0.0)</DefaultValue>
            <DefaultValue Name="CreateHandles">False</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="RepeatCount">
                <Link NodeId="qtuwexcyeyastxquyutyuuvsbafxfpup" Name="Result" />
            </Constraint>
            <Constraint Name="ObjectsToMove">
                <Link NodeId="avfsqaytwrubtvyqarswsuqudparvssw" Name="Objects" />
            </Constraint>
            <Constraint Name="Distance.Y">
                <Link NodeId="dddeassauvbctveyyxudefsypepsfccu" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Operators\NodeOperatorMultiplication.pypsub</PyP>
        <Uuid>fbcuxevdqxqetvsbbscpfpsssvbeywqe</Uuid>
        <Name>OperatorMultiplication</Name>
        <Enabled>True</Enabled>
        <ID>uavcpfeutufbtxffauvcxxrfsqdvvper</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="Value1">
                <Link NodeId="qtuwexcyeyastxquyutyuuvsbafxfpup" Name="Result" />
            </Constraint>
            <Constraint Name="Value2">
                <Link NodeId="dddeassauvbctveyyxudefsypepsfccu" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Util\NodeFunctionXY.pypsub</PyP>
        <Uuid>cvdedyqdqrfetpsuarpeeqrytcfrptfp</Uuid>
        <Name>FunctionXY</Name>
        <Enabled>True</Enabled>
        <ID>cdasbsbweyqftaeuassrwtaqrypwxbcw</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Function">x % y</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="X">
                <Link NodeId="dvqfayuuaywutrsrxexsfttybdveavxc" Name="Length" />
            </Constraint>
            <Constraint Name="Y">
                <Link NodeId="taycqdudwcettffwyeeyqtqubfuqtrux" Name="Value" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Transformation\NodeMoveByVector.pypsub</PyP>
        <Uuid>qqfxubdwuyvwttaqyuuybdbwtawddxpd</Uuid>
        <Name>MoveByVector</Name>
        <Enabled>True</Enabled>
        <ID>uddafbcpwfqctscbacfvrdcbseuxepqv</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Distance">Vector3D(-225.044, 0.0, 0.0)</DefaultValue>
            <DefaultValue Name="CreateHandles">False</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="ObjectsToMove">
                <Link NodeId="fxxeytdwwwbqtpdcxyabawffcvcpweet" Name="Point" />
            </Constraint>
            <Constraint Name="Distance.X">
                <Link NodeId="uusvtuxpcutsteccxvqtarybyfawuyyy" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Transformation\NodeMoveByVector.pypsub</PyP>
        <Uuid>qqfxubdwuyvwttaqyuuybdbwtawddxpd</Uuid>
        <Name>MoveByVector</Name>
        <Enabled>True</Enabled>
        <ID>yxtbqpxutxtbtqvvxcxrcrsxydvwqwyp</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Distance">Vector3D(225.044, 0.0, 0.0)</DefaultValue>
            <DefaultValue Name="CreateHandles">False</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="RepeatCount">
                <Link NodeId="cdasbsbweyqftaeuassrwtaqrypwxbcw" Name="Result" />
            </Constraint>
            <Constraint Name="ObjectsToMove">
                <Link NodeId="uddafbcpwfqctscbacfvrdcbseuxepqv" Name="Objects" />
            </Constraint>
            <Constraint Name="Distance.X">
                <Link NodeId="rbeafxvbawsxtceuadwxefwcefbqefea" Name="Length" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Transformation\NodeMoveByVector.pypsub</PyP>
        <Uuid>qqfxubdwuyvwttaqyuuybdbwtawddxpd</Uuid>
        <Name>MoveByVector</Name>
        <Enabled>True</Enabled>
        <ID>pusbccfqywtbtafvaffsucysccrqvexu</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Distance">Vector3D(0.0, -350.012, 0.0)</DefaultValue>
            <DefaultValue Name="CreateHandles">False</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="ObjectsToMove">
                <Link NodeId="yxtbqpxutxtbtqvvxcxrcrsxydvwqwyp" Name="Objects" />
            </Constraint>
            <Constraint Name="Distance.Y">
                <Link NodeId="uavcpfeutufbtxffauvcxxrfsqdvvper" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\List\Modify\NodeListMerge.pypsub</PyP>
        <Uuid>qcdtwxpfrdvbtqdyxbwfqufpyeuyeaeb</Uuid>
        <Name>ListMerge</Name>
        <Enabled>True</Enabled>
        <ID>ydxfxfwxyutdttccycafqubxydewcatf</ID>
        <Constraints>
            <Constraint Name="ListsToMerge">
                <Link NodeId="pscrxeexadcutrtvbqqrysfarbrxwwws" Name="Objects" />
                <Link NodeId="pusbccfqywtbtafvaffsucysccrqvexu" Name="Objects" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Script\NodeExecPythonScript.pypsub</PyP>
        <Uuid>222C1220-BF36-4B7D-AAF9-A9FFF1C3B73A</Uuid>
        <Name>#place smart symbol</Name>
        <Enabled>True</Enabled>
        <ID>ccdvyrtqrsprtsdwxvyadbcyarautxru</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Script">import NemAll_Python_Geometry as AllplanGeo
import NemAll_Python_BaseElements as AllplanBaseElements
import NemAll_Python_BasisElements as AllplanBasisElements
import NemAll_Python_AllplanSettings as AllplanSettings
from pathlib import Path

def function_to_execute(bar_shape, point):
    
    usr_path = AllplanSettings.AllplanPaths.GetUsrPath()    
    path = usr_path + "Library\\US Toolbox\\Shape schedule\\" + bar_shape + ".nmk"
    print(path)
    
    my_file = Path(path)
    if not my_file.is_file():
        
        text_prop = AllplanBasisElements.TextProperties()
        text_prop.Height = .2
        text_prop.Width = text_prop.Height
        text_prop.Alignment = AllplanBasisElements.TextAlignment.eLeftBottom
        com_prop = AllplanBaseElements.CommonProperties()
        com_prop.GetGlobalProperties()

        location = AllplanGeo.Point2D(point.X, point.Y)
        text_element = AllplanBasisElements.TextElement(com_prop, text_prop, bar_shape + " not found", location)
        return text_element
    
    placement_mat = AllplanGeo.Matrix3D()
    placement_mat.SetTranslation(AllplanGeo.Vector3D(point))
    lib_ele_prop = AllplanBasisElements.LibraryElementProperties(path, AllplanBasisElements.LibraryElementType.eSmartSymbol, placement_mat)
    lib_element = AllplanBasisElements.LibraryElement(lib_ele_prop)
    
    return lib_element</DefaultValue>
            <DefaultValue Name="CreateModelObjects">True</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Parameter" ListState="2">
                <Link NodeId="eyadxfcabupatcewxwtxdydvtryfsdcq" Name="Result" />
                <Link NodeId="ydxfxfwxyutdttccycafqubxydewcatf" Name="MergedList" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Objects\NodeBox.pypsub</PyP>
        <Uuid>tsuwpydcwabvtuexyffsfxetaxrxaqab</Uuid>
        <Name>Box</Name>
        <Enabled>True</Enabled>
        <ID>qaavyvecqbrctfffxsppexuqsrcqdxuv</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Length">25.4</DefaultValue>
            <DefaultValue Name="Width">25.4</DefaultValue>
            <DefaultValue Name="Height">25.4</DefaultValue>
            <DefaultValue Name="PlacementPointXPosition">1013</DefaultValue>
            <DefaultValue Name="PlacementPointYPosition">1013</DefaultValue>
            <DefaultValue Name="CreateHandles">False</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="PlacementPoint">
                <Link NodeId="fxxeytdwwwbqtpdcxyabawffcvcpweet" Name="Point" />
            </Constraint>
        </Constraints>
    </SubElement>
</Element>