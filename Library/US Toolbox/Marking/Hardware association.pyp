<?xml version="1.0" encoding="utf-8"?>
<Element>
    <PropertyPalette>
        <Tab TextId="1" Text="Main page">
            <Expander TextId="9" Text="Selection">
                <Node ID="xeusxtfqxbvstfwtbpvvrtvwsdbscuxr" />
            </Expander>
            <Expander TextId="23" Text="Execute">
                <Node ID="cfrcxwubectytpcuaqyyyvytddxffyqe" />
            </Expander>
            <Expander TextId="21" Text="Attribute selection">
                <Node ID="truqywrasaaytcdbxbcyvrrbertvqaur" />
                <Node ID="pfxxfyfysfvxtxewatfqcfsfeudcbbry" />
            </Expander>
            <Expander TextId="25" Text="Options">
                <Node ID="tcwccdeuwspcttcuaqppdudvaffysrfe" />
                <Node ID="rupyvvrsessytwarxrcsxudfqtdwctby" />
                <Node ID="dfvxptcvdvrutaxwxrtxuxbrtfutexxe" />
                <Node ID="sqxbprddevfvtbvtxbpsuffbadvuueey" />
            </Expander>
            <Expander TextId="10" Text="Results">
                <Node ID="qqedwbcbrtwttafwbteeyfdvduttdpaq" />
                <Node ID="asqcqcadsvwbttrybcrcaavutccrqtfc" />
                <Node ID="yfetvxcbwudftrryaepwqbsauvdwddaq" />
                <Node ID="dvuvufaedvprtsqybqeytdatuvsccapd" />
                <Node ID="vfsuftftuxxvtvfwbvbfsvxfwpqxpvrq" />
                <Node ID="xpaxqxervdystbqxxdudrexcrsdqtcbf" />
            </Expander>
        </Tab>
        <Tab TextId="15" Text="Object filter">
            <Expander TextId="12" Text="Architecural objects">
                <Node ID="qcwqbqtersxytsdyyfwqwftasdevtbsy" />
            </Expander>
            <Expander TextId="13" Text="3D objects">
                <Node ID="ubvrbuvpstettccwaxqstcpexbsubvwy" />
            </Expander>
            <Expander TextId="14" Text="Additional objects">
                <Node ID="sfsvadwyvaydtrfuyvecssdcpeqxtfqx" />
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
        <SubElements>Hardware association.pyp</SubElements>
    </Script>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\ModelObjects\Selection\NodeSelectObjectsByAreaInput.pypsub</PyP>
        <Uuid>ddpvextxcuyptyvvxapaavcyrvtatdbu</Uuid>
        <Name>SelectObjectsByAreaInput</Name>
        <Enabled>True</Enabled>
        <ID>xeusxtfqxbvstfwtbpvvrtvwsdbscuxr</ID>
        <DefaultValues>
            <DefaultValue Name="DisplayText" Text="Select objects and reinforcement" />
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\ModelObjects\Filter\NodeFilterObject3D.pypsub</PyP>
        <Uuid>ebuycaddxceptarwxvbfupradsdyaype</Uuid>
        <Name>FilterObject3D</Name>
        <Enabled>True</Enabled>
        <ID>ubvrbuvpstettccwaxqstcpexbsubvwy</ID>
        <DefaultValues>
            <DefaultValue Name="DisplayNames">[(Name=3D Circle|Selected=False|Type=d911f9af-662a-47c4-b0f4-c4a11024464e);(Name=3D Line|Selected=False|Type=7c9630cb-1c36-43a2-839c-ed95011e5583);(Name=3D Polyline|Selected=False|Type=c420cbaa-287f-492d-b54d-12e3d7207447);(Name=3D Spline|Selected=False|Type=ae9f4867-e81b-41d5-804c-f28acdaf4045);(Name=3D Surface|Selected=False|Type=89c02990-a819-4786-8712-7f27f0263607);(Name=3D object|Selected=True|Type=fe417b11-20d2-4b3b-8fa7-03e9ad743b21);(Name=Custom Component|Selected=True|Type=55062743-c900-468d-8b3d-43da24fd3da7);(Name=Cylinder|Selected=True|Type=0536725b-2491-4e6c-abcf-2525cadefeb3);(Name=General 3D Curve|Selected=True|Type=0ee77489-a131-4d96-a9db-13279190f128);(Name=General 3D Object|Selected=True|Type=a01400b0-4a94-4257-a48a-3dd5628c9999);(Name=General 3D Surface|Selected=True|Type=5897b7a9-47be-44a2-99a2-bc2474072080);(Name=Offset 3D Polyline - Line|Selected=True|Type=deaf16ce-fa9f-44a4-a111-bdbdbca9de2e);(Name=Sphere|Selected=True|Type=12680299-3f43-4eb3-921d-76d46341c6ae)]</DefaultValue>
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Script\NodeExecPythonScript.pypsub</PyP>
        <Uuid>222C1220-BF36-4B7D-AAF9-A9FFF1C3B73A</Uuid>
        <Name>ExecPythonScript</Name>
        <Enabled>True</Enabled>
        <ID>bdxsstarvdxftcatbfcacxebtdttsudu</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Script">def function_to_execute(items):
    names = []
    for item in items:
        if item[1]:
            names.append(item[0])
    return names</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Parameter">
                <Link NodeId="ubvrbuvpstettccwaxqstcpexbsubvwy" Name="DisplayNames" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\ModelObjects\Filter\NodeFilterArchitectureObject.pypsub</PyP>
        <Uuid>fwrrfvsbqcqutweyxreyfqfpdqpycxrx</Uuid>
        <Name>FilterArchitectureObject</Name>
        <Enabled>True</Enabled>
        <ID>qcwqbqtersxytsdyyfwqwftasdevtbsy</ID>
        <DefaultValues>
            <DefaultValue Name="DisplayNames">[(Name=Chimney|Selected=True|Type=b5a1beda-2075-43f2-9e01-3bdf944de77c);(Name=Column|Selected=True|Type=ac9415e3-4337-4860-8cd4-2f0d48596f12);(Name=Downstand Beam, Upstand Beam|Selected=True|Type=2b866eae-9440-4ba8-a86d-b40563e211c2);(Name=Flush pier|Selected=True|Type=303fdda8-ead7-4ae9-aab8-12c64e46f00d);(Name=Plumbing Component|Selected=True|Type=954b8810-b6e8-4627-a5b4-36dcf9568837);(Name=Polygonal plumbing component|Selected=True|Type=4a51992a-f4e1-49d8-b824-9aaaeb16e136);(Name=Slab layer|Selected=True|Type=48722469-d049-4617-b171-4286eb0037c5);(Name=Upstand, circular|Selected=True|Type=00856462-6448-475a-85e7-6e420e690954);(Name=Upstand, entity-based|Selected=True|Type=1fd1f313-f7ad-4524-ae4b-ee775fc84903);(Name=Upstand, polygonal|Selected=True|Type=ffb7d35b-0b34-45b5-90dc-d7fdf4dac90d);(Name=Upstand, straight|Selected=True|Type=c09ec0b9-6738-4aa4-9cff-15ea2b564986);(Name=Wall, circular|Selected=True|Type=53c4f607-d02c-4547-ae5a-4ffac62a4e8d);(Name=Wall, entity-based|Selected=True|Type=bef805c4-315b-4cae-b791-e426481329ef);(Name=Wall, polygonal|Selected=True|Type=97fe6ddc-7e8a-4fd0-b1ed-edeafebfaade);(Name=Wall, profiled|Selected=True|Type=1bfffcaf-c2cc-4250-a8ab-3ed7cadfadb4);(Name=Wall, straight|Selected=True|Type=ec7f50b0-1a27-49d6-b6a2-007b854513c7)]</DefaultValue>
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Script\NodeExecPythonScript.pypsub</PyP>
        <Uuid>222C1220-BF36-4B7D-AAF9-A9FFF1C3B73A</Uuid>
        <Name>ExecPythonScript</Name>
        <Enabled>True</Enabled>
        <ID>qubeysrycrtctabeycxxxepxxvxruprb</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Script">def function_to_execute(items):
    names = []
    for item in items:
        if item[1]:
            if "Wall" in item[0]:
                names.append(item[0].replace("Wall", "Wall layer"))
            else:
                names.append(item[0])
    return names</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Parameter">
                <Link NodeId="qcwqbqtersxytsdyyfwqwftasdevtbsy" Name="DisplayNames" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\InputControls\Edit\NodeListStringInput.pypsub</PyP>
        <Uuid>wxsuvssarfsqtcwsxxedqwuscwsxcqav</Uuid>
        <Name>&gt;&gt;additional obects</Name>
        <Enabled>True</Enabled>
        <ID>sfsvadwyvaydtrfuyvecssdcpeqxtfqx</ID>
        <DefaultValues>
            <DefaultValue Name="ListLength">3</DefaultValue>
            <DefaultValue Name="Strings">[Strip Foundation;Block Foundation;Slab Foundation]</DefaultValue>
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\List\Modify\NodeListMerge.pypsub</PyP>
        <Uuid>qcdtwxpfrdvbtqdyxbwfqufpyeuyeaeb</Uuid>
        <Name>ListMerge</Name>
        <Enabled>True</Enabled>
        <ID>qewfsfwtvrqdtvqxavdapwutauutvebe</ID>
        <Constraints>
            <Constraint Name="ListsToMerge">
                <Link NodeId="bdxsstarvdxftcatbfcacxebtdttsudu" Name="Result" />
                <Link NodeId="qubeysrycrtctabeycxxxepxxvxruprb" Name="Result" />
                <Link NodeId="sfsvadwyvaydtrfuyvecssdcpeqxtfqx" Name="Strings" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Modernized Library\Allplan Common\Palette Controls\NodeIntegerInput.pypsub</PyP>
        <Uuid>f0c44120-9991-4455-8159-81a856296956</Uuid>
        <Name>&gt;&gt;object (read)</Name>
        <Enabled>True</Enabled>
        <ID>truqywrasaaytcdbxbcyvrrbertvqaur</ID>
        <DefaultValues>
            <DefaultValue Name="Value" Text="Object (read)">507</DefaultValue>
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Modernized Library\Allplan Common\Palette Controls\NodeIntegerInput.pypsub</PyP>
        <Uuid>f0c44120-9991-4455-8159-81a856296956</Uuid>
        <Name>&gt;&gt;hardware (write)</Name>
        <Enabled>True</Enabled>
        <ID>pfxxfyfysfvxtxewatfqcfsfeudcbbry</ID>
        <DefaultValues>
            <DefaultValue Name="Value" Text="Hardware (write)">419</DefaultValue>
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\InputControls\NodeCheckboxInput.pypsub</PyP>
        <Uuid>wqpsqybfdwwdtrvrxfswyqfuuvwqrqvw</Uuid>
        <Name>&gt;&gt;avoid recheck</Name>
        <Enabled>True</Enabled>
        <ID>tcwccdeuwspcttcuaqppdudvaffysrfe</ID>
        <DefaultValues>
            <DefaultValue Name="Checkbox" Text="Avoid reinforcement re-check" />
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Modernized Library\Allplan Common\Palette Controls\NodeLengthInput.pypsub</PyP>
        <Uuid>9369cfcc-e084-4a1b-a5b1-b30c1be89367</Uuid>
        <Name>&gt;&gt;shell thickness</Name>
        <Enabled>True</Enabled>
        <ID>dfvxptcvdvrutaxwxrtxuxbrtfutexxe</ID>
        <DefaultValues>
            <DefaultValue Name="Length" Text="Shell thickness" />
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\InputControls\NodeCheckboxInput.pypsub</PyP>
        <Uuid>wqpsqybfdwwdtrvrxfswyqfuuvwqrqvw</Uuid>
        <Name>&gt;&gt;extra intersection check</Name>
        <Enabled>True</Enabled>
        <ID>rupyvvrsessytwarxrcsxudfqtdwctby</ID>
        <DefaultValues>
            <DefaultValue Name="Checkbox" Text="Extra intersection check" />
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\InputControls\NodeCheckboxInput.pypsub</PyP>
        <Uuid>wqpsqybfdwwdtrvrxfswyqfuuvwqrqvw</Uuid>
        <Name>&gt;&gt;double sided shell</Name>
        <Enabled>True</Enabled>
        <ID>sqxbprddevfvtbvtxbpsuffbadvuueey</ID>
        <DefaultValues>
            <DefaultValue Name="Checkbox" Text="Double sided shell" />
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Workflow\NodePause.pypsub</PyP>
        <Uuid>7A721A7E-9DA5-451D-B180-98DA293A9006</Uuid>
        <Name>Pause</Name>
        <Enabled>True</Enabled>
        <ID>cfrcxwubectytpcuaqyyyvytddxffyqe</ID>
        <DefaultValues>
            <DefaultValue Name="Continue" Text="Confirm attributes and filters" />
        </DefaultValues>
        <Constraints>
            <Constraint Name="Objects">
                <Link NodeId="xeusxtfqxbvstfwtbpvvrtvwsdbscuxr" Name="SelectedObjects" />
                <Link NodeId="qewfsfwtvrqdtvqxavdapwutauutvebe" Name="MergedList" />
                <Link NodeId="truqywrasaaytcdbxbcyvrrbertvqaur" Name="Value" />
                <Link NodeId="pfxxfyfysfvxtxewatfqcfsfeudcbbry" Name="Value" />
                <Link NodeId="tcwccdeuwspcttcuaqppdudvaffysrfe" Name="Checkbox" />
                <Link NodeId="dfvxptcvdvrutaxwxrtxuxbrtfutexxe" Name="Length" />
                <Link NodeId="rupyvvrsessytwarxrcsxudfqtdwctby" Name="Checkbox" />
                <Link NodeId="sqxbprddevfvtbvtxbpsuffbadvuueey" Name="Checkbox" />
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
import time

def function_to_execute(objects, checked_objects, read_attribute, write_attribute, avoid_recheck, shell_thickness, extra_intersection_check, double_sided_shell):
    start_time = time.perf_counter()
    bad_objects_found = []
    bars_found = 0
    fixtures_found = 0
    collisions_found = 0
    collisions_found_bars = 0
    collisions_found_fixtures = 0
    
    single_association = True

    object_list = []    
    objects = [objects] if not isinstance(objects, list) else objects
    for object in objects:       
        if str(object) in checked_objects:
        
            attributes = AllplanBaseElements.ElementsAttributeService.GetAttributes(object, AllplanBaseElements.eAttibuteReadState.ReadAllAndComputable)
            object_name = "Unamed"
            for attribute in attributes:
                if attribute[0] == read_attribute:
                    object_name = attribute[1]
                    break
            
            object_geometry = object.GetModelGeometry()
            if isinstance(object_geometry, AllplanGeo.Polyhedron3D):
                err, object_geometry = AllplanGeo.CreateBRep3D(object_geometry)
                if str(err) == "eError":
                        print("failed to create brep from polyheadron: " + object_name)
                        bad_objects_found.append(object_name)
                        continue
            
            if shell_thickness &gt; 1.:
                for i in range(0, object_geometry.GetFaceCount()):
                    err, face = AllplanGeo.CreateBRep3D(object_geometry, i)
                    face_offset = AllplanGeo.FaceOffset(face)
                    err, shell = face_offset.Shell(shell_thickness, AllplanGeo.FaceOffset.eFaceOffsetDirection.eNormalDirection, False, False, None)
                    if err == AllplanGeo.eGeometryErrorCode.eOK:
                        err, object_geometry = AllplanGeo.MakeUnion(object_geometry, shell)
                    if double_sided_shell:
                        err, shell == face_offset.Shell(shell_thickness, AllplanGeo.FaceOffset.eFaceOffsetDirection.eBothSide, False, False, None)
                        if err == AllplanGeo.eGeometryErrorCode.eOK:
                            err, object_geometry = AllplanGeo.MakeUnion(object_geometry, shell)
            
            object_list.append([object_name, object_geometry])            
    
    for object in objects:
        if str(object) == "Instance of smart symbol" or str(object) == "Symbol fixture":
            fixtures_found += 1
            geo = object.GetModelGeometry()
            geo = geo[0]
            if isinstance(geo, AllplanGeo.Polyhedron3D):
                    err, geo = AllplanGeo.CreateBRep3D(geo)                    
            
            collisions = []
            for model_object in object_list:
                    object_body = model_object[1]
                    object_name = model_object[0]
                    
                    is_colliding = AllplanGeo.Colliding(geo, object_body)
                    
                    if extra_intersection_check and (not is_colliding):
                        err, intersection = AllplanGeo.MakeIntersection(geo, object_body)
                        is_colliding = intersection.IsValid()

                    if is_colliding:
                        if not object_name in collisions:
                            collisions.append(object_name)
                            collisions_found_fixtures += 1
                        if single_association:
                            break
                            
            if len(collisions) &gt; 0:
                collisions = ", ".join(collisions)            
                element_list = AllplanElementAdapter.BaseElementAdapterList()
                element_list.append(object)
                attr_list = []
                attr_list.append((write_attribute, collisions))            
                AllplanBaseElements.ElementsAttributeService.ChangeAttributes(attr_list, element_list)
        
        print(str(object))
        if str(object) == "Bar display":
            
            bars_found += 1
            
            BarReinforcement = AllplanElementAdapter.BaseElementAdapterList()
            parent = AllplanElementAdapter.BaseElementAdapterParentElementService.GetParentElement(object)
            while "null" not in str(parent):
                if str(parent) == "Place Bar Shape" or str(parent) == "Area reinforcement, multiple placements" or str(parent) == "Place in line" or str(parent) == "Place in polygon":                
                    BarReinforcement.append(parent)
                parent = AllplanElementAdapter.BaseElementAdapterParentElementService.GetParentElement(parent)
            
            if avoid_recheck:
                attributes = AllplanBaseElements.ElementsAttributeService.GetAttributes(BarReinforcement[0], AllplanBaseElements.eAttibuteReadState.ReadAllAndComputable)
                found = False
                for attribute in attributes:
                    if attribute[0] == write_attribute:
                        found = True
                        break                    
                if found:
                    continue
            
            
            bar_lines = get_bar_geometry(object)
            
            collision_weight = {}
            for bar_line in bar_lines:                
                bar_body = AllplanGeo.BRep3D.CreateWireBody(bar_line)
                
                for model_object in object_list:
                    object_body = model_object[1]
                    object_name = model_object[0]
                
                    if AllplanGeo.Colliding(bar_body, object_body):
                        
                        err, intersection = AllplanGeo.MakeIntersection(bar_body, object_body)
                        
                        encased_bar_line = AllplanGeo.Polyline3D()
                        err, vertices = intersection.GetVertices()
                        for vertex in vertices:
                            encased_bar_line += vertex                        
                        length = AllplanGeo.CalcLength(encased_bar_line) 
                        
                        if object_name in collision_weight:
                            collision_weight[object_name] += length
                        else:
                            collision_weight[object_name] = length    
            
            if len(collision_weight) &gt; 0:
                if len(collision_weight) == 1:
                    main_collider = list(collision_weight)[0]
                else:
                    main_collider = max(collision_weight, key=collision_weight.get)
                    
                collisions_found_bars += 1              
                element_list = AllplanElementAdapter.BaseElementAdapterList()
                element_list.append(object)
                attr_list = []
                attr_list.append((write_attribute, main_collider))            
                AllplanBaseElements.ElementsAttributeService.ChangeAttributes(attr_list, BarReinforcement)
                
    elapsed_time = time.perf_counter() - start_time
    print("elapsed_time")
    print(elapsed_time)
    bad_objects_found = ", ".join(bad_objects_found)
    return [len(object_list), bars_found, fixtures_found, collisions_found_bars, collisions_found_fixtures, bad_objects_found]
    # return object_list


def get_bar_geometry(element):
    bars_representation = AllplanBaseElements.GetElement(element)
    
    bar_placement = bars_representation.GetBarPlacement()
    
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
                <Link NodeId="cfrcxwubectytpcuaqyyyvytddxffyqe" Name="Objects" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\List\Access\NodeListItem.pypsub</PyP>
        <Uuid>qrrxaafrcpveteaaaapdpwsrdbpafpwr</Uuid>
        <Name>ListItem</Name>
        <Enabled>True</Enabled>
        <ID>fetppyevbyuxtffrbvvsrrtcdprvexfa</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Index">0</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="List">
                <Link NodeId="vysdcaxfwfxstydvxcuftqeabwvfxyut" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\General\NodeConvertDataType.pypsub</PyP>
        <Uuid>B543081A-75F8-4497-8571-075BD0792208</Uuid>
        <Name>ConvertDataType</Name>
        <Enabled>True</Enabled>
        <ID>ucwadbdtffavtpasbyusccqcbewuucda</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="TargetType">1246</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Source">
                <Link NodeId="fetppyevbyuxtffrbvvsrrtcdprvexfa" Name="Element" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\General\NodeShowInPalette.pypsub</PyP>
        <Uuid>wsusctbsrtfutwatbqefersswqfrrwqy</Uuid>
        <Name>ShowInPalette</Name>
        <Enabled>True</Enabled>
        <ID>qqedwbcbrtwttafwbteeyfdvduttdpaq</ID>
        <DefaultValues>
            <DefaultValue Name="ValueInPalette" Text="Objects found" />
        </DefaultValues>
        <Constraints>
            <Constraint Name="Value">
                <Link NodeId="ucwadbdtffavtpasbyusccqcbewuucda" Name="Output" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\List\Access\NodeListItem.pypsub</PyP>
        <Uuid>qrrxaafrcpveteaaaapdpwsrdbpafpwr</Uuid>
        <Name>ListItem</Name>
        <Enabled>True</Enabled>
        <ID>acyaqyrrcsyatyyaxvxevdcvepspxxrw</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="List">
                <Link NodeId="vysdcaxfwfxstydvxcuftqeabwvfxyut" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\General\NodeConvertDataType.pypsub</PyP>
        <Uuid>B543081A-75F8-4497-8571-075BD0792208</Uuid>
        <Name>ConvertDataType</Name>
        <Enabled>True</Enabled>
        <ID>wxdvxbabqctatfpyabtpytvxpetuyeur</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="TargetType">1246</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Source">
                <Link NodeId="acyaqyrrcsyatyyaxvxevdcvepspxxrw" Name="Element" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\General\NodeShowInPalette.pypsub</PyP>
        <Uuid>wsusctbsrtfutwatbqefersswqfrrwqy</Uuid>
        <Name>ShowInPalette</Name>
        <Enabled>True</Enabled>
        <ID>asqcqcadsvwbttrybcrcaavutccrqtfc</ID>
        <DefaultValues>
            <DefaultValue Name="ValueInPalette" Text="Bars found" />
        </DefaultValues>
        <Constraints>
            <Constraint Name="Value">
                <Link NodeId="wxdvxbabqctatfpyabtpytvxpetuyeur" Name="Output" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\List\Access\NodeListItem.pypsub</PyP>
        <Uuid>qrrxaafrcpveteaaaapdpwsrdbpafpwr</Uuid>
        <Name>ListItem</Name>
        <Enabled>True</Enabled>
        <ID>uupdsptapdaxtepubpvbccspvaxctasq</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Index">3</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="List">
                <Link NodeId="vysdcaxfwfxstydvxcuftqeabwvfxyut" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\General\NodeConvertDataType.pypsub</PyP>
        <Uuid>B543081A-75F8-4497-8571-075BD0792208</Uuid>
        <Name>ConvertDataType</Name>
        <Enabled>True</Enabled>
        <ID>vyabrxrpyyvetrtwaapwqtwrdeaupfbb</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="TargetType">1246</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Source">
                <Link NodeId="uupdsptapdaxtepubpvbccspvaxctasq" Name="Element" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\General\NodeShowInPalette.pypsub</PyP>
        <Uuid>wsusctbsrtfutwatbqefersswqfrrwqy</Uuid>
        <Name>ShowInPalette</Name>
        <Enabled>True</Enabled>
        <ID>yfetvxcbwudftrryaepwqbsauvdwddaq</ID>
        <DefaultValues>
            <DefaultValue Name="ValueInPalette" Text="Bar collsions found" />
        </DefaultValues>
        <Constraints>
            <Constraint Name="Value">
                <Link NodeId="vyabrxrpyyvetrtwaapwqtwrdeaupfbb" Name="Output" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\List\Access\NodeListItem.pypsub</PyP>
        <Uuid>qrrxaafrcpveteaaaapdpwsrdbpafpwr</Uuid>
        <Name>ListItem</Name>
        <Enabled>True</Enabled>
        <ID>tcebepuvfdfvtrysbcfxppwvxsdaqcys</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Index">2</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="List">
                <Link NodeId="vysdcaxfwfxstydvxcuftqeabwvfxyut" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\General\NodeConvertDataType.pypsub</PyP>
        <Uuid>B543081A-75F8-4497-8571-075BD0792208</Uuid>
        <Name>ConvertDataType</Name>
        <Enabled>True</Enabled>
        <ID>tqdyryerbrwtttsdauvccwqxdbefuvvt</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="TargetType">1246</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Source">
                <Link NodeId="tcebepuvfdfvtrysbcfxppwvxsdaqcys" Name="Element" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\General\NodeShowInPalette.pypsub</PyP>
        <Uuid>wsusctbsrtfutwatbqefersswqfrrwqy</Uuid>
        <Name>ShowInPalette</Name>
        <Enabled>True</Enabled>
        <ID>dvuvufaedvprtsqybqeytdatuvsccapd</ID>
        <DefaultValues>
            <DefaultValue Name="ValueInPalette" Text="Fixtures found" />
        </DefaultValues>
        <Constraints>
            <Constraint Name="Value">
                <Link NodeId="tqdyryerbrwtttsdauvccwqxdbefuvvt" Name="Output" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\List\Access\NodeListItem.pypsub</PyP>
        <Uuid>qrrxaafrcpveteaaaapdpwsrdbpafpwr</Uuid>
        <Name>ListItem</Name>
        <Enabled>True</Enabled>
        <ID>urtyexsaxerwtqpsaeauxpqfrxbwrdas</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Index">4</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="List">
                <Link NodeId="vysdcaxfwfxstydvxcuftqeabwvfxyut" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\General\NodeConvertDataType.pypsub</PyP>
        <Uuid>B543081A-75F8-4497-8571-075BD0792208</Uuid>
        <Name>ConvertDataType</Name>
        <Enabled>True</Enabled>
        <ID>cdbfqtsbacuwtvvxavrecfxvcyetvtpw</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="TargetType">1246</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Source">
                <Link NodeId="urtyexsaxerwtqpsaeauxpqfrxbwrdas" Name="Element" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\General\NodeShowInPalette.pypsub</PyP>
        <Uuid>wsusctbsrtfutwatbqefersswqfrrwqy</Uuid>
        <Name>ShowInPalette</Name>
        <Enabled>True</Enabled>
        <ID>vfsuftftuxxvtvfwbvbfsvxfwpqxpvrq</ID>
        <DefaultValues>
            <DefaultValue Name="ValueInPalette" Text="Fixture collisions found" />
        </DefaultValues>
        <Constraints>
            <Constraint Name="Value">
                <Link NodeId="cdbfqtsbacuwtvvxavrecfxvcyetvtpw" Name="Output" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\List\Access\NodeListItem.pypsub</PyP>
        <Uuid>qrrxaafrcpveteaaaapdpwsrdbpafpwr</Uuid>
        <Name>ListItem</Name>
        <Enabled>True</Enabled>
        <ID>uetrqtdbcyebtrdaywtwvduqacepaqsf</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Index">5</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="List">
                <Link NodeId="vysdcaxfwfxstydvxcuftqeabwvfxyut" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\General\NodeConvertDataType.pypsub</PyP>
        <Uuid>B543081A-75F8-4497-8571-075BD0792208</Uuid>
        <Name>ConvertDataType</Name>
        <Enabled>True</Enabled>
        <ID>yscqctqewsevtvrwbqxctpqvttqrbtsx</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="TargetType">1247</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Source">
                <Link NodeId="uetrqtdbcyebtrdaywtwvduqacepaqsf" Name="Element" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\General\NodeShowInPalette.pypsub</PyP>
        <Uuid>wsusctbsrtfutwatbqefersswqfrrwqy</Uuid>
        <Name>ShowInPalette</Name>
        <Enabled>True</Enabled>
        <ID>xpaxqxervdystbqxxdudrexcrsdqtcbf</ID>
        <DefaultValues>
            <DefaultValue Name="ValueInPalette" Text="Bad objects found" />
        </DefaultValues>
        <Constraints>
            <Constraint Name="Value">
                <Link NodeId="yscqctqewsevtvrwbqxctpqvttqrbtsx" Name="Output" />
            </Constraint>
        </Constraints>
    </SubElement>
</Element>