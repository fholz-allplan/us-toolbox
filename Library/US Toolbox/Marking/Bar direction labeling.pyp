<?xml version="1.0" encoding="utf-8"?>
<Element>
    <PropertyPalette>
        <Tab TextId="1" Text="Main page">
            <Expander TextId="9" Text="Selection">
                <Node ID="xeusxtfqxbvstfwtbpvvrtvwsdbscuxr" />
            </Expander>
            <Expander TextId="17" Text="Settings">
                <Node ID="vfuefqcwvwpbtbctybcrqcdddawdfvqv" />
            </Expander>
            <Expander Text="Results">
                <Node ID="wdyvceaadrwctereypvuftbvavdqaaqd" />
                <Node ID="fqdrfctvutvxtbrbxdbwqbarxbxtevtx" />
                <Node ID="wuqfwcafarwqtutyxtdwetexteudycqe" />
                <Node ID="fqtwvbrfbspetudcyrtdprcvubbawyyy" />
                <Node ID="sycbuyqptcpetptrbbcwxpvcbeqtvftd" />
                <Node ID="tufdfcptrsxpteuubweyraruryrapxqw" />
            </Expander>
        </Tab>
        <Tab TextId="15" Text="Object filter">
            <Expander TextId="12" Text="Architecural objects" />
            <Expander TextId="13" Text="3D objects" />
            <Expander TextId="14" Text="Additional objects" />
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
        <SubElements>Bar direction labeling.pyp</SubElements>
    </Script>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\ModelObjects\Selection\NodeSelectObjectsByAreaInput.pypsub</PyP>
        <Uuid>ddpvextxcuyptyvvxapaavcyrvtatdbu</Uuid>
        <Name>SelectObjectsByAreaInput</Name>
        <Enabled>True</Enabled>
        <ID>xeusxtfqxbvstfwtbpvvrtvwsdbscuxr</ID>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Modernized Library\Allplan Common\Palette Controls\NodeIntegerInput.pypsub</PyP>
        <Uuid>f0c44120-9991-4455-8159-81a856296956</Uuid>
        <Name>Integer Input</Name>
        <Enabled>True</Enabled>
        <ID>vfuefqcwvwpbtbctybcrqcdddawdfvqv</ID>
        <DefaultValues>
            <DefaultValue Name="Value" Text="Direction text attribute">501</DefaultValue>
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\List\Access\NodeListLength.pypsub</PyP>
        <Uuid>syadurdfbtxrtvtbyfctqesvcsxfbawx</Uuid>
        <Name>ListLength</Name>
        <Enabled>True</Enabled>
        <ID>sppwpxeracqutdrdbsbsydpqadftsdwx</ID>
        <Constraints>
            <Constraint Name="List">
                <Link NodeId="xeusxtfqxbvstfwtbpvvrtvwsdbscuxr" Name="SelectedObjects" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\General\NodeShowInPalette.pypsub</PyP>
        <Uuid>wsusctbsrtfutwatbqefersswqfrrwqy</Uuid>
        <Name>ShowInPalette</Name>
        <Enabled>True</Enabled>
        <ID>wdyvceaadrwctereypvuftbvavdqaaqd</ID>
        <DefaultValues>
            <DefaultValue Name="ValueInPalette" Text="Items selected" />
        </DefaultValues>
        <Constraints>
            <Constraint Name="Value">
                <Link NodeId="sppwpxeracqutdrdbsbsydpqadftsdwx" Name="Length" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Script\NodeExecPythonScript.pypsub</PyP>
        <Uuid>222C1220-BF36-4B7D-AAF9-A9FFF1C3B73A</Uuid>
        <Name>ExecPythonScript</Name>
        <Enabled>True</Enabled>
        <ID>vysdcaxfwfxstydvxcuftqeabwvfxyut</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Script">import NemAll_Python_IFW_ElementAdapter as AllplanElementAdapter
import NemAll_Python_BaseElements as AllplanBaseElements
import NemAll_Python_Geometry as AllplanGeo

def function_to_execute(objects, attribute):
    print("$$$$$$$$$$$$$$")
    
    directions_found = [0, 0, 0]  
    objects = [objects] if not isinstance(objects, list) else objects
    bars_found = 0
    for object in objects: 
        
        if str(object) == "Bar display":
            bars_found += 1
            
            BarReinforcement = AllplanElementAdapter.BaseElementAdapterList()
            parent = AllplanElementAdapter.BaseElementAdapterParentElementService.GetParentElement(object)
            while "null" not in str(parent):
                if str(parent) == "Place Bar Shape" or str(parent) == "Area reinforcement, multiple placements" or str(parent) == "Place in line" or str(parent) == "Place in polygon":                
                    BarReinforcement.append(parent)
                parent = AllplanElementAdapter.BaseElementAdapterParentElementService.GetParentElement(parent)
            
            bar_lines = get_bar_geometry(object) 
            bar_line = bar_lines[0]
            
            direction = "Horizontal"
            DSI = 2
            
            for point in bar_line.Points:
                if abs(point.Z - bar_line.Points[0].Z) &gt; 1:
                    direction = "Diagonal"
                    DSI = 3
                    break
            
            if direction != "Horizontal":   
                if len(bar_line.Points) == 2:
                    if abs(bar_line.Points[0].X - bar_line.Points[1].X) &lt; 1 and abs(bar_line.Points[0].Y - bar_line.Points[1].Y) &lt; 1:
                        direction = "Vertical"
                        DSI = 1
                else:
                    bar_plane = AllplanGeo.Plane3D(bar_line.Points[0], bar_line.Points[1], bar_line.Points[2])
                    if bar_plane.Vector.Z &lt; 0.1:
                        direction = "Vertical"
                        DSI = 1
            
            directions_found[DSI - 1] += 1
            
            atts = dict(AllplanBaseElements.ElementsAttributeService.GetAttributes(BarReinforcement[0]))
            if not (attribute in atts) or atts[attribute] != direction:
                element_list = AllplanElementAdapter.BaseElementAdapterList()
                element_list.append(object)
                attr_list = []
                attr_list.append((attribute, direction))
                attr_list.append((1013, DSI))
                AllplanBaseElements.ElementsAttributeService.ChangeAttributes(attr_list, BarReinforcement)
                
    return [bars_found, directions_found[0], directions_found[1], directions_found[2]]

def get_bar_geometry(element):
    bar_representation = AllplanBaseElements.GetElement(element)
    bar_placement = bar_representation.GetBarPlacement()
    
    # position first bar in space
    bending_shape = bar_placement.GetBendingShape()
    shape_polyline = bending_shape.GetShapePolyline()
    
    placement_matrix = bar_placement.GetPlacementMatrix()
    
    new_shape_polyline = AllplanGeo.Polyline3D()
    for point in shape_polyline.Points:
        new_shape_polyline += point * placement_matrix
    
    
    # copy bar to remaining positions
    distance_vector = bar_placement.GetDistanceVector()
    transformation_matrix = AllplanGeo.Matrix3D()
    transformation_matrix.SetTranslation(distance_vector)
    
    bar_count = bar_placement.GetBarCount()
    
    polylines = []
    polylines.append(new_shape_polyline)
    
    for x in range(bar_count - 1):
        polylines.append(polylines[-1] * transformation_matrix)
    
    return polylines</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Parameter">
                <Link NodeId="xeusxtfqxbvstfwtbpvvrtvwsdbscuxr" Name="SelectedObjects" />
                <Link NodeId="vfuefqcwvwpbtbctybcrqcdddawdfvqv" Name="Value" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\List\Access\NodeListItem.pypsub</PyP>
        <Uuid>qrrxaafrcpveteaaaapdpwsrdbpafpwr</Uuid>
        <Name>ListItem</Name>
        <Enabled>True</Enabled>
        <ID>aedycxvsyvactcutaeuepstqfpbferbr</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Index">0</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="List" ListState="2">
                <Link NodeId="vysdcaxfwfxstydvxcuftqeabwvfxyut" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\General\NodeConvertDataType.pypsub</PyP>
        <Uuid>B543081A-75F8-4497-8571-075BD0792208</Uuid>
        <Name>ConvertDataType</Name>
        <Enabled>True</Enabled>
        <ID>xadcwxuqdapetrdfbxudrfxtybdbbqef</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="TargetType">1246</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Source">
                <Link NodeId="aedycxvsyvactcutaeuepstqfpbferbr" Name="Element" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\General\NodeShowInPalette.pypsub</PyP>
        <Uuid>wsusctbsrtfutwatbqefersswqfrrwqy</Uuid>
        <Name>ShowInPalette</Name>
        <Enabled>True</Enabled>
        <ID>fqdrfctvutvxtbrbxdbwqbarxbxtevtx</ID>
        <DefaultValues>
            <DefaultValue Name="ValueInPalette" Text="Bars found" />
        </DefaultValues>
        <Constraints>
            <Constraint Name="Value">
                <Link NodeId="xadcwxuqdapetrdfbxudrfxtybdbbqef" Name="Output" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\List\Access\NodeListItem.pypsub</PyP>
        <Uuid>qrrxaafrcpveteaaaapdpwsrdbpafpwr</Uuid>
        <Name>ListItem</Name>
        <Enabled>True</Enabled>
        <ID>aycxvfbvxtvrtewrybwbrdapvfdtdvdq</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="List" ListState="2">
                <Link NodeId="vysdcaxfwfxstydvxcuftqeabwvfxyut" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\General\NodeConvertDataType.pypsub</PyP>
        <Uuid>B543081A-75F8-4497-8571-075BD0792208</Uuid>
        <Name>ConvertDataType</Name>
        <Enabled>True</Enabled>
        <ID>fabasqsyqvcctetsbwyqcbqedtdxuqxs</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="TargetType">1246</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Source">
                <Link NodeId="aycxvfbvxtvrtewrybwbrdapvfdtdvdq" Name="Element" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\General\NodeShowInPalette.pypsub</PyP>
        <Uuid>wsusctbsrtfutwatbqefersswqfrrwqy</Uuid>
        <Name>ShowInPalette</Name>
        <Enabled>True</Enabled>
        <ID>wuqfwcafarwqtutyxtdwetexteudycqe</ID>
        <DefaultValues>
            <DefaultValue Name="ValueInPalette" Text="Vertical bars" />
        </DefaultValues>
        <Constraints>
            <Constraint Name="Value">
                <Link NodeId="fabasqsyqvcctetsbwyqcbqedtdxuqxs" Name="Output" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\List\Access\NodeListItem.pypsub</PyP>
        <Uuid>qrrxaafrcpveteaaaapdpwsrdbpafpwr</Uuid>
        <Name>ListItem</Name>
        <Enabled>True</Enabled>
        <ID>dvequffucucutcqcbededypvwdeduqve</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Index">2</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="List" ListState="2">
                <Link NodeId="vysdcaxfwfxstydvxcuftqeabwvfxyut" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\General\NodeConvertDataType.pypsub</PyP>
        <Uuid>B543081A-75F8-4497-8571-075BD0792208</Uuid>
        <Name>ConvertDataType</Name>
        <Enabled>True</Enabled>
        <ID>vpasvqauvbrvtpypxsvsffvdsrcxfdbs</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="TargetType">1246</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Source">
                <Link NodeId="dvequffucucutcqcbededypvwdeduqve" Name="Element" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\General\NodeShowInPalette.pypsub</PyP>
        <Uuid>wsusctbsrtfutwatbqefersswqfrrwqy</Uuid>
        <Name>ShowInPalette</Name>
        <Enabled>True</Enabled>
        <ID>fqtwvbrfbspetudcyrtdprcvubbawyyy</ID>
        <DefaultValues>
            <DefaultValue Name="ValueInPalette" Text="Horizontal bars" />
        </DefaultValues>
        <Constraints>
            <Constraint Name="Value">
                <Link NodeId="vpasvqauvbrvtpypxsvsffvdsrcxfdbs" Name="Output" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\List\Access\NodeListItem.pypsub</PyP>
        <Uuid>qrrxaafrcpveteaaaapdpwsrdbpafpwr</Uuid>
        <Name>ListItem</Name>
        <Enabled>True</Enabled>
        <ID>usbqfxucbtqptdtsxffpvbbyppubeppx</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Index">3</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="List" ListState="2">
                <Link NodeId="vysdcaxfwfxstydvxcuftqeabwvfxyut" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\General\NodeConvertDataType.pypsub</PyP>
        <Uuid>B543081A-75F8-4497-8571-075BD0792208</Uuid>
        <Name>ConvertDataType</Name>
        <Enabled>True</Enabled>
        <ID>erqebvspxuattqfyyydcxudasacfbbdy</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="TargetType">1246</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Source">
                <Link NodeId="usbqfxucbtqptdtsxffpvbbyppubeppx" Name="Element" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\General\NodeShowInPalette.pypsub</PyP>
        <Uuid>wsusctbsrtfutwatbqefersswqfrrwqy</Uuid>
        <Name>ShowInPalette</Name>
        <Enabled>True</Enabled>
        <ID>sycbuyqptcpetptrbbcwxpvcbeqtvftd</ID>
        <DefaultValues>
            <DefaultValue Name="ValueInPalette" Text="Diagonal bars" />
        </DefaultValues>
        <Constraints>
            <Constraint Name="Value">
                <Link NodeId="erqebvspxuattqfyyydcxudasacfbbdy" Name="Output" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Operators\NodeMassSubtraction.pypsub</PyP>
        <Uuid>stfpvdrquyestwdsyxturvbwqwbvbayp</Uuid>
        <Name>MassSubtraction</Name>
        <Enabled>True</Enabled>
        <ID>srysxvcxuxcytupqararrcyvcpeuresx</ID>
        <Constraints>
            <Constraint Name="Value">
                <Link NodeId="xadcwxuqdapetrdfbxudrfxtybdbbqef" Name="Output" />
            </Constraint>
            <Constraint Name="SubtractionValues">
                <Link NodeId="fabasqsyqvcctetsbwyqcbqedtdxuqxs" Name="Output" />
                <Link NodeId="vpasvqauvbrvtpypxsvsffvdsrcxfdbs" Name="Output" />
                <Link NodeId="erqebvspxuattqfyyydcxudasacfbbdy" Name="Output" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\General\NodeShowInPalette.pypsub</PyP>
        <Uuid>wsusctbsrtfutwatbqefersswqfrrwqy</Uuid>
        <Name>ShowInPalette</Name>
        <Enabled>True</Enabled>
        <ID>tufdfcptrsxpteuubweyraruryrapxqw</ID>
        <DefaultValues>
            <DefaultValue Name="ValueInPalette" Text="Unidentified bars" />
        </DefaultValues>
        <Constraints>
            <Constraint Name="Value">
                <Link NodeId="srysxvcxuxcytupqararrcyvcpeuresx" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
</Element>