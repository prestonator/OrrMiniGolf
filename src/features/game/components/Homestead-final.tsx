import * as THREE from "three";
import { useFrame } from "@react-three/fiber";
import React from "react";
import { useGLTF } from "@react-three/drei";
import { HOMESTEAD_URL } from "../modelUrl";
import type { GLTF } from "three-stdlib";
import { a, useSpring } from "@react-spring/three";

type GLTFAction = THREE.AnimationClip;

type GLTFResult = GLTF & {
  nodes: {
    tree: THREE.Mesh;
    green: THREE.Mesh;
    Bonfire: THREE.Mesh;
    Hen: THREE.Group;
    Cattle: THREE.Group;
    Pigs: THREE.Group;
    Shovel4: THREE.Mesh;
    Trolley: THREE.Mesh;
    Water_Shower: THREE.Mesh;
    Well: THREE.Mesh;
    Storage_Shed: THREE.Mesh;
    Farm_House: THREE.Mesh;
    Ground001: THREE.Mesh;
    House_Part: THREE.Mesh;
    Plant_Sand: THREE.Mesh;
    Road: THREE.Mesh;
    Horse: THREE.Group;
    House: THREE.Mesh;
    Big_Fan: THREE.Mesh;
    Grass: THREE.Mesh;
    Plants: THREE.Mesh;
    Plants_Growing: THREE.Mesh;
    Plants_Mature: THREE.Mesh;
    Hen_House: THREE.Mesh;
    Lamp: THREE.Mesh;
    Part: THREE.Mesh;
    Pitch_Fork: THREE.Mesh;
    Tent: THREE.Mesh;
    Cut_Tree: THREE.Mesh;
    Fence: THREE.Mesh;
    Gates: THREE.Mesh;
    Wooden_Platforms: THREE.Mesh;
    Hitching_Posts: THREE.Mesh;
    Out_Door: THREE.Mesh;
    Pant_Shirt_Hang: THREE.Mesh;
    Sand_Stone: THREE.Mesh;
    Tree: THREE.Mesh;
    Shrubs: THREE.Mesh;
    Barrels: THREE.Mesh;
    Crates: THREE.Mesh;
    Troughs: THREE.Mesh;
    Tree6: THREE.Mesh;
    Washroom: THREE.Mesh;
    Water_Basket: THREE.Mesh;
    Wood: THREE.Mesh;
  };
  materials: {
    Tree_Fence_Sand_Material: THREE.MeshStandardMaterial;
    Landscape_Hills: THREE.MeshStandardMaterial;
    Landscape_Woodland: THREE.MeshStandardMaterial;
    Landscape_Loam: THREE.MeshStandardMaterial;
    Bonfire_Well_Material: THREE.MeshStandardMaterial;
    Homestead_Timber: THREE.MeshStandardMaterial;
    Yard_Earth: THREE.MeshStandardMaterial;
    Landscape_Prairie: THREE.MeshStandardMaterial;
    Homestead_Supplies: THREE.MeshStandardMaterial;
    Plants_Grass_Fan_Material: THREE.MeshStandardMaterial;
    Garden_Crops: THREE.MeshStandardMaterial;
    Tent_Hen_House_Material: THREE.MeshStandardMaterial;
  };
  animations: GLTFAction[];
};
interface StageGroupProps {
  stage: number;
  currentStage: number;
  children?: React.ReactNode;
}

function PopInGroup({ stage, currentStage, children }: StageGroupProps) {
  const { scale } = useSpring({
    from: { scale: 0 },
    to: { scale: currentStage >= stage ? 1 : 0 },
    delay: (stage - 1) * 200,
    config: { tension: 170, friction: 15 },
  });
  return <a.group scale={scale}>{children}</a.group>;
}

function DropDownGroup({ stage, currentStage, children }: StageGroupProps) {
  const { scale, position } = useSpring({
    from: { scale: 0, position: [0, 0, 5000] },
    to: {
      scale: currentStage >= stage ? 1 : 0,
      position: currentStage >= stage ? [0, 0, 0] : [0, 0, 5000],
    },
    delay: (stage - 1) * 200,
    config: { tension: 120, friction: 14 },
  });
  return (
    <a.group
      scale={scale}
      position={position as unknown as [number, number, number]}
    >
      {children}
    </a.group>
  );
}

const livestock = { Pigs: 15, Hen: 17, Cattle: 20, Horse: 21 } as const;

function IdleAnimal({ root, clip }: { root: THREE.Group; clip: THREE.AnimationClip | null }) {
  // Keep transforms independent of the shared useGLTF cache and other canvases.
  const animal = React.useMemo(() => {
    const copy = root.clone();
    copy.traverse((part) => {
      part.castShadow = part.receiveShadow = true;
    });
    return copy;
  }, [root]);
  const mixer = React.useMemo(() => new THREE.AnimationMixer(animal), [animal]);
  React.useEffect(() => {
    if (!clip) return;
    const action = mixer.clipAction(clip).play();
    return () => {
      action.stop();
      mixer.uncacheRoot(animal);
    };
  }, [animal, clip, mixer]);
  useFrame((_, delta) => mixer.update(delta));
  return <primitive object={animal} />;
}

type ModelProps = React.JSX.IntrinsicElements["group"] & {
  currentStage?: number;
};

export function Model({ currentStage = 1, ...props }: ModelProps) {
  const { nodes, materials, animations } = useGLTF(HOMESTEAD_URL) as unknown as GLTFResult;
  const crops =
    currentStage >= 22
      ? nodes.Plants_Mature
      : currentStage >= 18
        ? nodes.Plants_Growing
        : nodes.Plants;

  return (
    <group {...props} dispose={null}>
      {(Object.keys(livestock) as (keyof typeof livestock)[]).map((name) => {
        const stage = livestock[name];
        if (currentStage < stage) return null;
        const clip = THREE.AnimationClip.findByName(animations, name + "_Idle");
        return (
          <PopInGroup key={name} stage={stage} currentStage={currentStage}>
            <IdleAnimal root={nodes[name]} clip={clip} />
          </PopInGroup>
        );
      })}
      <group rotation={[Math.PI / 2, 0, 0]} scale={0.01}>
        {/* Stage 1: Base Land & Trees */}
        <group>
          <mesh
            receiveShadow
            geometry={nodes.Ground001.geometry}
            material={materials.Landscape_Prairie}
          />
          <mesh
            castShadow
            geometry={nodes.green.geometry}
            material={materials.Landscape_Hills}
          />
          <mesh
            receiveShadow
            geometry={nodes.Road.geometry}
            material={materials.Yard_Earth}
          />
          <mesh
            castShadow
            receiveShadow
            geometry={nodes.Sand_Stone.geometry}
            material={materials.Landscape_Woodland}
          />
          <mesh
            castShadow
            receiveShadow
            geometry={nodes.Shrubs.geometry}
            material={materials.Landscape_Woodland}
          />
          <mesh
            castShadow
            receiveShadow
            geometry={nodes.Tree.geometry}
            material={materials.Landscape_Woodland}
          />
          <mesh
            castShadow
            receiveShadow
            geometry={nodes.Tree6.geometry}
            material={materials.Landscape_Woodland}
          />
          <mesh
            castShadow
            receiveShadow
            geometry={nodes.tree.geometry}
            material={materials.Landscape_Woodland}
          />
        </group>

        {/* Stage 2: Grass Detail Appears */}
        <PopInGroup stage={2} currentStage={currentStage}>
          <mesh
            castShadow
            receiveShadow
            geometry={nodes.Grass.geometry}
            material={materials.Landscape_Woodland}
          />
        </PopInGroup>

        {/* Stage 3: Settlers Arrive (Tents) */}
        <DropDownGroup stage={3} currentStage={currentStage}>
          <mesh
            castShadow
            receiveShadow
            geometry={nodes.Tent.geometry}
            material={materials.Tent_Hen_House_Material}
          />
        </DropDownGroup>

        {/* Stage 4: First Fire */}
        <PopInGroup stage={4} currentStage={currentStage}>
          <mesh
            castShadow
            receiveShadow
            geometry={nodes.Bonfire.geometry}
            material={materials.Homestead_Supplies}
          />
        </PopInGroup>

        {/* Stage 5: Basic Sanitation */}
        <DropDownGroup stage={5} currentStage={currentStage}>
          <mesh
            castShadow
            receiveShadow
            geometry={nodes.Washroom.geometry}
            material={materials.Homestead_Timber}
          />
        </DropDownGroup>

        {/* Stage 6: Groundbreaking Tools */}
        <PopInGroup stage={6} currentStage={currentStage}>
          <mesh
            castShadow
            receiveShadow
            geometry={nodes.Shovel4.geometry}
            material={materials.Homestead_Supplies}
          />
        </PopInGroup>

        {/* Stage 7: Clearing Land */}
        <DropDownGroup stage={7} currentStage={currentStage}>
          <mesh
            castShadow
            receiveShadow
            geometry={nodes.Cut_Tree.geometry}
            material={materials.Landscape_Woodland}
          />
        </DropDownGroup>

        {/* Stage 8: Well and barrels */}
        <DropDownGroup stage={8} currentStage={currentStage}>
          <mesh
            castShadow
            receiveShadow
            geometry={nodes.Well.geometry}
            material={materials.Homestead_Supplies}
          />
          <mesh
            castShadow
            receiveShadow
            geometry={nodes.Barrels.geometry}
            material={materials.Homestead_Supplies}
          />
        </DropDownGroup>

        {/* Stage 9: Tilling the Soil */}
        <DropDownGroup stage={9} currentStage={currentStage}>
          <mesh
            receiveShadow
            geometry={nodes.Plant_Sand.geometry}
            material={materials.Landscape_Loam}
          />
        </DropDownGroup>

        {/* Stage 10: Watering Equipment */}
        <PopInGroup stage={10} currentStage={currentStage}>
          <mesh
            castShadow
            receiveShadow
            geometry={nodes.Water_Shower.geometry}
            material={materials.Homestead_Supplies}
          />
        </PopInGroup>

        {/* Stage 11: Lumber and crates */}
        <PopInGroup stage={11} currentStage={currentStage}>
          <mesh
            castShadow
            receiveShadow
            geometry={nodes.Wood.geometry}
            material={materials.Homestead_Supplies}
          />
          <mesh
            castShadow
            receiveShadow
            geometry={nodes.Crates.geometry}
            material={materials.Homestead_Supplies}
          />
        </PopInGroup>

        {/* Stage 12: Building the Coop */}
        <DropDownGroup stage={12} currentStage={currentStage}>
          <mesh
            castShadow
            receiveShadow
            geometry={nodes.Hen_House.geometry}
            material={materials.Homestead_Timber}
          />
        </DropDownGroup>

        {/* Stage 13: Evening Light */}
        <PopInGroup stage={13} currentStage={currentStage}>
          <mesh
            castShadow
            receiveShadow
            geometry={nodes.Lamp.geometry}
            material={materials.Homestead_Supplies}
          />
        </PopInGroup>

        {/* Stage 14: Crops Sprout */}
        <PopInGroup stage={14} currentStage={currentStage}>
          <mesh
            castShadow
            receiveShadow
            geometry={crops.geometry}
            material={materials.Garden_Crops}
          />
        </PopInGroup>

        {/* Stage 15: Perimeter Fencing */}
        <DropDownGroup stage={15} currentStage={currentStage}>
          <mesh
            castShadow
            receiveShadow
            geometry={nodes.Fence.geometry}
            material={materials.Homestead_Timber}
          />
          <mesh
            castShadow
            receiveShadow
            geometry={nodes.Gates.geometry}
            material={materials.Homestead_Timber}
          />
        </DropDownGroup>

        {/* Stage 16: Well Bucket */}
        <PopInGroup stage={16} currentStage={currentStage}>
          <mesh
            castShadow
            receiveShadow
            geometry={nodes.Water_Basket.geometry}
            material={materials.Homestead_Supplies}
          />
        </PopInGroup>

        {/* Stage 18: Wheelbarrows */}
        <PopInGroup stage={18} currentStage={currentStage}>
          <mesh
            castShadow
            receiveShadow
            geometry={nodes.Trolley.geometry}
            material={materials.Homestead_Supplies}
          />
        </PopInGroup>

        {/* Stage 19: Windmill */}
        <PopInGroup stage={19} currentStage={currentStage}>
          <mesh
            castShadow
            receiveShadow
            geometry={nodes.Big_Fan.geometry}
            material={materials.Plants_Grass_Fan_Material}
          />
        </PopInGroup>

        {/* Stage 20: Hay Storage */}
        <DropDownGroup stage={20} currentStage={currentStage}>
          <mesh
            castShadow
            receiveShadow
            geometry={nodes.Wooden_Platforms.geometry}
            material={materials.Homestead_Timber}
          />
          <mesh
            castShadow
            receiveShadow
            geometry={nodes.Storage_Shed.geometry}
            material={materials.Homestead_Timber}
          />
          <mesh
            castShadow
            receiveShadow
            geometry={nodes.Part.geometry}
            material={materials.Tent_Hen_House_Material}
          />
        </DropDownGroup>

        {/* Stage 21: Horse, wagon, hitching posts and troughs */}
        <PopInGroup stage={21} currentStage={currentStage}>
          <mesh
            castShadow
            receiveShadow
            geometry={nodes.Hitching_Posts.geometry}
            material={materials.Homestead_Timber}
          />
          <mesh
            castShadow
            receiveShadow
            geometry={nodes.Troughs.geometry}
            material={materials.Homestead_Supplies}
          />
        </PopInGroup>

        {/* Stage 22: Completed Residence */}
        <DropDownGroup stage={22} currentStage={currentStage}>
          <mesh
            castShadow
            receiveShadow
            geometry={nodes.House_Part.geometry}
            material={materials.Homestead_Timber}
          />
          <mesh
            castShadow
            receiveShadow
            geometry={nodes.House.geometry}
            material={materials.Homestead_Timber}
          />
        </DropDownGroup>

        {/* Stage 23: Storm Shelter */}
        <DropDownGroup stage={23} currentStage={currentStage}>
          <mesh
            castShadow
            receiveShadow
            geometry={nodes.Out_Door.geometry}
            material={materials.Homestead_Timber}
          />
        </DropDownGroup>

        {/* Stage 24: Domestic Details (Clothesline) */}
        <PopInGroup stage={24} currentStage={currentStage}>
          <mesh
            castShadow
            receiveShadow
            geometry={nodes.Pant_Shirt_Hang.geometry}
            material={materials.Homestead_Supplies}
          />
        </PopInGroup>

        {/* Stage 25: Big Red Barn */}
        <DropDownGroup stage={25} currentStage={currentStage}>
          <mesh
            castShadow
            receiveShadow
            geometry={nodes.Farm_House.geometry}
            material={materials.Homestead_Timber}
          />
        </DropDownGroup>

        {/* Stage 26: Pitchforks (Leaning on the Barn) */}
        <PopInGroup stage={26} currentStage={currentStage}>
          <mesh
            castShadow
            receiveShadow
            geometry={nodes.Pitch_Fork.geometry}
            material={materials.Homestead_Supplies}
          />
        </PopInGroup>
      </group>
    </group>
  );
}
